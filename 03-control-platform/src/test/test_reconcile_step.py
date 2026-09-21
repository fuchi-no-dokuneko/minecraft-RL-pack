import asyncio
from types import SimpleNamespace as NS
from mc_platform.state import Registry
from mc_platform.sessions import Sessions
from mc_platform.reconnect import reconcile
from mc_platform.lease_recovery import retain


def test_reconcile_waits_for_pending_step_before_releasing_orphan():
    async def run():
        r=Registry();w=r.register(NS(world_uuid='w',incarnation=1),dict(episode_id='e',
            mode='STEPPING',actors=[dict(actor_uuid='a',actor_session_id='orphan')]))
        w.reconciled=False;seen=[]
        async def invoke(request,operation):
            seen.append(operation)
            if operation=='Observe' and seen.count('Observe')==2:w.info['mode']='FROZEN'
            if operation=='ReleaseActor':
                assert w.info['mode']=='FROZEN'
                w.info['actors'][0]['actor_session_id']=''
            return dict(code='OK')
        c=NS(registry=r,router=NS(invoke=invoke),sessions=Sessions(),evaluators={'w':object()})
        await reconcile(c,w,None)
        assert seen[:3]==['Observe','Observe','ReleaseActor'] and w.reconciled
        assert 'w' not in c.evaluators
    asyncio.run(run())


def test_reset_keeps_expired_matching_lease_for_expiry_cleanup():
    s=Sessions();a=s.acquire(s.actors,('w','a'),'mcp');a['deadline']=0
    w=NS(world_uuid='w',info=dict(actors=[dict(actor_uuid='a',actor_session_id=a['session_id'])]))
    assert retain(s,w,expiry=False)==[] and ('w','a') in s.actors
    assert len(retain(s,w))==1 and ('w','a') not in s.actors
