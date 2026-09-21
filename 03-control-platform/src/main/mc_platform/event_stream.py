import asyncio
import json
from .world_views import listing


async def stream(registry, request, cursor, sessions=None):
    while not await request.is_disconnected():
        first = registry.events[0]["event_id"] if registry.events else str(registry.event_counter+1)
        if cursor < int(first)-1 or cursor > registry.event_counter:
            cursor=registry.event_counter
            value=dict(event_type="SNAPSHOT_REQUIRED", event_cursor=str(cursor), worlds=listing(registry,sessions))
            yield f'id: {cursor}\ndata: {json.dumps(value)}\n\n'
        for event in list(registry.events):
            if int(event["event_id"]) > cursor:
                cursor=int(event["event_id"])
                yield f'id: {cursor}\ndata: {json.dumps(event)}\n\n'
        yield ": heartbeat\n\n"
        await asyncio.sleep(.25)
