import asyncio,time
from types import SimpleNamespace as NS
from mc_contracts.models import Request
from mc_platform.control import Control
from mc_platform.sessions import Sessions


def test_actor_heartbeat_neither_requires_nor_renews_foreign_environment():
    async def run():
        world=NS(world_uuid='w',incarnation=1,info=dict(episode_id='e'),reconciled=True)
        sessions=Sessions();control=Control(NS(get=lambda _:world),None,sessions)
        env=sessions.acquire(sessions.environments,'w','a')
        actor=sessions.acquire(sessions.actors,('w','witch'),'b')
        before=env['deadline'];actor['deadline']=time.monotonic()+1
        request=Request(request_id='heartbeat',world_uuid='w',incarnation=1,episode_id='e',
            args=dict(actors=[dict(actor_uuid='witch',actor_session_id=actor['session_id'])]))
        reply=await control.execute(request,'Heartbeat')
        assert reply['code']=='OK' and env['deadline']==before
        assert actor['deadline']>time.monotonic()+4
        sessions.environments.clear()
        assert (await control.execute(request,'Heartbeat'))['code']=='OK'
        request.args={}
        assert (await control.execute(request,'Heartbeat'))['code']=='CONTROL_CONFLICT'
    asyncio.run(run())
