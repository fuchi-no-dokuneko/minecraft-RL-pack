import asyncio
from types import SimpleNamespace as NS
from mc_platform.state import Registry
from mc_platform.router import Router
from mc_platform.sessions import Sessions
from mc_platform.expiry import sweep


def test_unresponsive_world_cannot_block_other_world_release():
    async def run():
        registry=Registry();sessions=Sessions()
        worlds={wid:registry.register(NS(world_uuid=wid,incarnation=1),dict(episode_id='e')) for wid in ['a','b']}
        for wid in worlds:sessions.acquire(sessions.environments,wid,'job')['deadline']=0
        router=Router(registry)
        task=asyncio.create_task(sweep(NS(registry=registry,sessions=sessions,router=router)))
        try:
            await asyncio.wait_for(worlds['a'].queue.get(),1)
            command=await asyncio.wait_for(worlds['b'].queue.get(),1)
            assert set(sessions.environments)=={'a','b'}
            worlds['b'].pending[command.identity.request_id].set_result(dict(code='OK'))
            await asyncio.sleep(.05)
            assert set(sessions.environments)=={'a'}
            assert any(e['event_type']=='LEASE_EXPIRED' and e['world_uuid']=='b' for e in registry.events)
        finally:
            task.cancel();await asyncio.gather(task,return_exceptions=True)
            for world in worlds.values():
                for operation in world.operations.values():operation.cancel()
            await asyncio.gather(*(t for w in worlds.values() for t in w.operations.values()),return_exceptions=True)
    asyncio.run(run())
