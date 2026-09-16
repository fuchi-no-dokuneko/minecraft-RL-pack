import asyncio
import grpc
from mc_contracts.wire import body, packet
from mc_contracts.errors import DomainError
from mcwire.world_pb2_grpc import WorldLinkServicer


class Link(WorldLinkServicer):
    def __init__(self, registry):
        self.registry = registry

    async def Connect(self, messages, context):
        first = await anext(messages)
        if first.kind != "register":
            await context.abort(grpc.StatusCode.INVALID_ARGUMENT, "register first")
        try:
            w = self.registry.register(first.identity, body(first))
        except DomainError as error:
            await context.abort(grpc.StatusCode.ALREADY_EXISTS, error.code)
        reader = asyncio.create_task(self.consume(w, messages))
        try:
            while True:
                item = await w.queue.get()
                if item is None:
                    break
                yield item
        finally:
            reader.cancel()
            await asyncio.gather(reader, return_exceptions=True)
            w.connected = False
            for future in w.pending.values():
                if not future.done():
                    future.set_exception(DomainError("OUTCOME_UNKNOWN"))
            self.registry.event(w, "WORLD_DISCONNECTED", {})

    async def consume(self, w, messages):
        try:
            async for item in messages:
                if (item.identity.world_uuid != w.world_uuid or
                        item.identity.incarnation != w.incarnation):
                    continue
                payload = body(item)
                if item.kind == "heartbeat":
                    await w.queue.put(packet("heartbeat","",{},world_uuid=w.world_uuid,incarnation=w.incarnation))
                elif item.kind == "result":
                    future = w.pending.get(item.identity.request_id)
                    if future and not future.done():
                        future.set_result(payload)
                elif item.kind == "snapshot":
                    w.info.update(payload)
                elif item.kind == "event":
                    self.registry.event(w, item.operation, payload)
        finally:
            await w.queue.put(None)
