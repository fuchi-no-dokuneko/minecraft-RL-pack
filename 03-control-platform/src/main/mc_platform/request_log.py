import asyncio
from .history import prune


async def recorded(control, request, operation):
    key = request.world_uuid, request.incarnation, request.request_id
    if key in control.requests:
        return await asyncio.shield(control.requests[key])
    result = control.history.get(key)
    if result is not None:
        return result
    control.history.begin(key)

    async def execute():
        value = await control.execute(request, operation)
        control.history.finish(key, value)
        return value

    task = asyncio.create_task(execute())
    control.requests[key] = task
    prune(control.requests)
    return await asyncio.shield(task)
