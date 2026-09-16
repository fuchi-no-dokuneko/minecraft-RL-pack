import asyncio
from .history import prune
from .history_retention import READ_ONLY


async def recorded(control, request, operation):
    key = request.world_uuid, request.incarnation, request.request_id
    if key in control.requests:
        return await asyncio.shield(control.requests[key])
    result = control.history.get(key)
    if result is not None:
        return result
    durable = operation not in READ_ONLY
    if durable:
        control.history.begin(key)

    async def execute():
        value = await control.execute(request, operation)
        if durable:
            control.history.finish(key, value)
            world=control.registry.worlds.get(request.world_uuid)
            if world:
                control.history.maintain(world)
        return value

    task = asyncio.create_task(execute())
    control.requests[key] = task
    prune(control.requests)
    return await asyncio.shield(task)
