import asyncio
import time
import grpc
from mc_contracts.wire import body, packet
from mc_contracts.errors import DomainError
from mcwire.world_pb2_grpc import WorldLinkServicer
from .link_deadline import watched,expired,acknowledge


class Link(WorldLinkServicer):
    def __init__(self, registry,control=None):
        self.registry,self.control = registry,control
        self.timeout=5

    async def Connect(self, messages, context):
        first = await anext(messages)
        if first.kind != "register":
            await context.abort(grpc.StatusCode.INVALID_ARGUMENT, "register first")
        try:
            previous=self.registry.worlds.get(first.identity.world_uuid)
            w = self.registry.register(first.identity, body(first))
        except DomainError as error:
            await context.abort(grpc.StatusCode.ALREADY_EXISTS, error.code)
        reader = asyncio.create_task(self.consume(w, messages))
        recovery=None
        if self.control:
            from .reconnect import reconcile
            w.reconciled=False
            recovery=asyncio.create_task(reconcile(self.control,w,previous))
        try:
            while True:
                item = await w.queue.get()
                if item is None:
                    break
                if item.kind=='command':w.dispatched[item.identity.request_id]=time.monotonic()
                yield item
        finally:
            reader.cancel()
            await asyncio.gather(reader, return_exceptions=True)
            if recovery:
                recovery.cancel()
                await asyncio.gather(recovery,return_exceptions=True)
            w.connected = False
            for future in w.pending.values():
                if not future.done():
                    future.set_exception(DomainError("OUTCOME_UNKNOWN"))
            self.registry.event(w, "WORLD_DISCONNECTED", {})

    async def consume(self, w, messages):
        try:
            async for item in watched(messages,self.timeout):
                if (item.identity.world_uuid != w.world_uuid or
                        item.identity.incarnation != w.incarnation):
                    continue
                payload = body(item)
                if item.kind == "heartbeat":
                    await acknowledge(w)
                elif item.kind == "result":
                    future = w.pending.get(item.identity.request_id)
                    if future and not future.done():
                        future.set_result(payload)
                elif item.kind == "snapshot":
                    from .snapshot_update import update
                    update(self.registry,w,payload)
                    self.registry.event(w,'WORLD_SNAPSHOT',dict(tick=w.info.get('tick',0)))
                elif item.kind == "event":
                    self.registry.event(w, item.operation, payload)
        except TimeoutError:expired(self.registry,w)
        finally:
            await w.queue.put(None)
