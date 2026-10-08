import asyncio
from types import SimpleNamespace as NS
import pytest
from mc_contracts.models import Request
from mc_platform.control import Control
from mc_platform.state import Registry
from mc_platform.sessions import Sessions


@pytest.mark.parametrize('operation',['ReleaseEnvironment','TransferActor'])
def test_ownership_wait_excludes_old_session_step(operation):
    async def run():
        registry=Registry();sessions=Sessions()
        world=registry.register(NS(world_uuid='w',incarnation=1),
            dict(episode_id='e',tick=0,actors=[],visited_cells=[]))
        env=sessions.acquire(sessions.environments,'w','owner')['session_id']
        actor=sessions.acquire(sessions.actors,('w','a'),'owner')['session_id']
        entered,release=asyncio.Event(),asyncio.Event();submitted=[]
        async def invoke(request,method):
            submitted.append(method)
            if method==operation:
                entered.set();await release.wait()
            return dict(code='OK',observation=world.info.copy())
        control=Control(registry,NS(invoke=invoke),sessions)
        def request(key,args):
            return Request(world_uuid='w',incarnation=1,episode_id='e',
                env_session_id=env,request_id=key,args=args)
        args=dict(mode='PLAY') if operation=='ReleaseEnvironment' else dict(
            actor_uuid='a',actor_session_id=actor,next_controller_id='next')
        pending=asyncio.create_task(control.call(request('handoff',args),operation))
        await asyncio.wait_for(entered.wait(),2)
        try:
            result=await control.call(request('step',dict(expected_tick=0,n_ticks=1)), 'Step')
            assert result['code']=='BUSY',result
            assert submitted==[operation],submitted
        finally:release.set();await pending
        assert not control.busy
        if operation=='ReleaseEnvironment':
            result=await control.call(request('old',dict(expected_tick=0,n_ticks=1)),'Step')
            assert result['code']=='CONTROL_CONFLICT'
    asyncio.run(run())
