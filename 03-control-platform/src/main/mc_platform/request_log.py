import asyncio
import json,time
from .history import prune
from .history_retention import READ_ONLY
from .history_io import history_io


async def recorded(control, request, operation):
    # Lease liveness must not queue behind persistence or cached read results.
    if operation=='Heartbeat':return await control.execute(request,operation)
    key = request.world_uuid, request.incarnation, request.request_id
    if key in control.requests:
        return await asyncio.shield(control.requests[key])
    durable = operation not in READ_ONLY
    started=time.perf_counter()
    if not hasattr(control,'history_gates'):control.history_gates={}
    gate=control.history_gates.setdefault(request.world_uuid,asyncio.Lock())

    async def execute():
        async with gate:
            result=await history_io(control.history,'get',key)
            if result is not None:return result
            if durable:await history_io(control.history,'begin',key)
        begun=time.perf_counter()
        value = await control.execute(request, operation)
        completed=time.perf_counter()
        if durable:
            await history_io(control.history,'finish',key,value)
            world=control.registry.worlds.get(request.world_uuid)
            if world:
                await history_io(control.history,'maintain',world)
        if operation in ('Step','Reset'):
            print('OPERATION_TIMING '+json.dumps(dict(request_id=request.request_id,
                world_uuid=request.world_uuid,operation=operation,begin_ms=(begun-started)*1000,
                control_ms=(completed-begun)*1000,history_ms=(time.perf_counter()-completed)*1000)),flush=True)
        return value

    # Reserve before the first await so concurrent retries share one operation.
    task = asyncio.create_task(execute())
    control.requests[key] = task
    prune(control.requests)
    return await asyncio.shield(task)
