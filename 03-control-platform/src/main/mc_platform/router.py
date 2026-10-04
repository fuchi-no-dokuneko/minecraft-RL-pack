import asyncio
import time
from mc_contracts.errors import DomainError
from mc_contracts.wire import packet
from .history import prune
from .snapshot_update import update


class Router:
    def __init__(self, registry):
        self.registry = registry

    async def invoke(self, request, operation):
        w = self.registry.get(request.world_uuid)
        if request.incarnation != w.incarnation:
            raise DomainError("WORLD_UNAVAILABLE", incarnation=w.incarnation)
        old = w.operations.get(request.request_id)
        if old:
            return await asyncio.shield(old)
        if request.episode_id != w.info.get("episode_id"):
            raise DomainError("STALE_EPISODE")
        task = asyncio.create_task(self.execute(w, request, operation))
        w.operations[request.request_id] = task
        prune(w.operations)
        return await asyncio.shield(task)

    async def execute(self, w, request, operation):
        queued=time.monotonic()
        w.sequence += 1
        future = asyncio.get_running_loop().create_future()
        w.pending[request.request_id] = future
        await w.queue.put(packet("command", operation, request.model_dump(),
            request_id=request.request_id, world_uuid=w.world_uuid,
            incarnation=w.incarnation, episode_id=request.episode_id,
            command_seq=w.sequence))
        try:
            result = await future
            received=time.monotonic();sent=w.dispatched.get(request.request_id,queued)
            result=dict(result,timings=dict(result.get('timings',{}),
                platform_queue_ms=(sent-queued)*1000,worldlink_roundtrip_ms=(received-sent)*1000))
            historical=operation=='Observe' and request.args.get('snapshot_id','current')!='current'
            if "observation" in result and not historical:
                update(self.registry,w,result['observation'],result)
            event = self.registry.event(w, "OPERATION_COMPLETED",
                dict(request_id=request.request_id, operation=operation, code=result.get("code")))
            return dict(result, request_id=request.request_id,
                        world_uuid=w.world_uuid, incarnation=w.incarnation,
                        event_cursor=event["event_id"])
        finally:
            w.pending.pop(request.request_id, None)
            w.dispatched.pop(request.request_id,None)

    def operation(self, world_uuid, request_id):
        w = self.registry.worlds.get(world_uuid)
        task = w.operations.get(request_id) if w else None
        if not task:
            return {"status": "OUTCOME_UNKNOWN"}
        if not task.done():
            return {"status": "RUNNING"}
        if task.cancelled() or task.exception():
            return {"status": "OUTCOME_UNKNOWN"}
        return {"status": "COMPLETED", "result": task.result()}
