import asyncio,json
from types import SimpleNamespace
from mc_platform.state import Registry
from mc_platform.sessions import Sessions
from mc_platform.world_views import listing
from mc_platform.event_stream import stream


def test_controller_views_are_scoped_and_do_not_mutate_native_snapshots():
    registry=Registry();sessions=Sessions()
    for name in ('a','b'):
        registry.register(SimpleNamespace(world_uuid=name,incarnation=1),
            dict(episode_id='episode',tick=10,actors=[dict(actor_uuid='actor',controller='EXTERNAL_WAIT')]))
    actor=sessions.acquire(sessions.actors,('a','actor'),'policy-a')
    sessions.acquire(sessions.environments,'a','job-a')
    values=listing(registry,sessions)
    assert values[0]['actor_controllers']=={'actor':'policy-a'}
    assert values[0]['environment_controller']=='job-a'
    assert values[1]['actor_controllers']=={} and values[1]['environment_controller'] is None
    assert 'actor_controllers' not in registry.worlds['a'].info
    actor['controller_id']='mcp-a';assert listing(registry,sessions)[0]['actor_controllers']['actor']=='mcp-a'
    class Connected:
        async def is_disconnected(self):return False
    async def check():
        source=stream(registry,Connected(),999,sessions)
        frame=await anext(source);await source.aclose()
        assert json.loads(frame.split('data: ',1)[1])['worlds']==listing(registry,sessions)
    asyncio.run(check())
    actor['deadline']=0;assert listing(registry,sessions)[0]['actor_controllers']=={}
