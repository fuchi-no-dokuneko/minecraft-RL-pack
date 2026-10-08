import asyncio
from mc_contracts.wire import packet


async def acknowledge(world):
    await world.queue.put(packet('heartbeat','',{},world_uuid=world.world_uuid,incarnation=world.incarnation))


async def watched(source,timeout):
    iterator=aiter(source)
    while True:
        try:item=await asyncio.wait_for(anext(iterator),timeout)
        except StopAsyncIteration:return
        yield item


def expired(registry,world):
    world.connected=False;world.info['ready']=False
    while not world.queue.empty():world.queue.get_nowait()
    registry.event(world,'WORLD_LINK_TIMEOUT',dict(reason='heartbeat deadline'))
