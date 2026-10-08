import asyncio
from types import SimpleNamespace as NS
import pytest
from mc_contracts.errors import DomainError
from mc_contracts.wire import packet
from mc_contracts.protocol import identity
from mc_platform.link import Link
from mc_platform.state import Registry


def test_stalled_open_link_expires_without_blocking_healthy_world():
    async def run():
        registry=Registry();link=Link(registry);link.timeout=.12
        async def source(wid,healthy):
            yield packet('register','',dict(ready=True,episode_id='e',contract=identity()),world_uuid=wid,incarnation=1)
            while True:
                yield packet('heartbeat','',{},world_uuid=wid,incarnation=1)
                await asyncio.sleep(.02 if healthy else 60)
        a=link.Connect(source('a',False),NS());b=link.Connect(source('b',True),NS())
        await anext(a);await anext(b)
        world=registry.worlds['a'];future=asyncio.get_running_loop().create_future()
        world.pending['pending']=future
        async def healthy():
            for _ in range(10):assert (await asyncio.wait_for(anext(b),.1)).kind=='heartbeat'
        progress=asyncio.create_task(healthy())
        try:
            with pytest.raises(StopAsyncIteration):await asyncio.wait_for(anext(a),.4)
            assert not world.connected
            assert not next(w for w in registry.listing() if w['world_uuid']=='a')['ready']
            with pytest.raises(DomainError,match='OUTCOME_UNKNOWN'):await future
            await progress
        finally:
            await a.aclose();await b.aclose();await progress
            if future.done() and not future.cancelled():future.exception()
    asyncio.run(run())
