import asyncio
from mc_mcp.lease_order import LeaseOrder
from mc_mcp.leases import Leases


def test_older_replies_do_not_replace_newer_control_bookkeeping():
    order=LeaseOrder()
    def result(seq,inc=1):return dict(world_uuid='w',incarnation=inc,observation=dict(command_seq=seq))
    assert order.accept(result(3),'environment')
    assert not order.accept(result(3),'environment')
    assert not order.accept(result(2),'environment')
    assert order.accept(result(2),'actor-b')
    assert order.accept(result(1,2),'environment')
    assert not order.accept(result(100),'environment')


def test_duplicate_acquire_and_old_release_preserve_active_renewal():
    async def scenario():
        leases=Leases(None);world=dict(world_uuid='w',incarnation=1)
        leases.acquire(None,world,'env');task=leases.tasks['w']
        leases.actor(None,world,'a','new');leases.acquire(None,world,'env')
        assert leases.tasks['w'] is task and leases.actors['w']=={'a':'new'}
        leases.released('w','ReleaseActor',dict(actor_uuid='a',actor_session_id='old'),'env')
        leases.released('w','ReleaseEnvironment',{},'old-env')
        assert leases.tasks['w'] is task and leases.actors['w']=={'a':'new'}
        await leases.close()
    asyncio.run(scenario())
