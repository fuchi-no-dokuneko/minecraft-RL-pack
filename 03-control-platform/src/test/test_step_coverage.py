import asyncio
from types import SimpleNamespace as NS
from mc_contracts.models import Request
from mc_platform.environment import environment


def test_incomplete_required_step_observation_never_evaluates_reward():
    async def run():
        async def invoke(*args):
            return dict(code='OK',actual_ticks=10,tick_start=0,tick_end=10,
                observation=dict(tick=10,coverage=dict(blocks='PENDING')))
        def forbidden(*args):raise AssertionError('Invalid transition evaluated')
        service=NS(router=NS(invoke=invoke),sessions=NS(environment=lambda *x:None),busy=set(),
            evaluators={'w':NS(synchronize=lambda *x:None,evaluate=forbidden)})
        request=Request(request_id='r',world_uuid='w',incarnation=1,episode_id='e',args=dict(
            expected_tick=0,n_ticks=10,actions=[],observation=dict(required_fields=['blocks'])))
        result=await environment(service,request,'Step',NS(world_uuid='w',info={}))
        assert result['code']=='OBSERVATION_UNAVAILABLE' and result['actual_ticks']==10
        assert result['missing_fields']==['blocks'] and result['sampling']=='discard'
        assert 'reward' not in result and not service.busy
    asyncio.run(run())


def test_region_page_uses_its_own_complete_coverage():
    from mc_platform.observation_coverage import enforce
    page=dict(code='OK',snapshot_id='s',coverage=dict(blocks='COMPLETE'),records=[{}])
    assert enforce(page,dict(required_fields=['blocks']))==page
