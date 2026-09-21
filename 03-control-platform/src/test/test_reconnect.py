import asyncio
from types import SimpleNamespace as NS
import pytest
from mc_contracts.errors import DomainError
from mc_platform.state import Registry
from mc_platform.sessions import Sessions
from mc_platform.lease_recovery import retain


def test_registry_rejects_older_generation_even_after_disconnect():
    r=Registry();w=r.register(NS(world_uuid='w',incarnation=2),dict(ready=True))
    w.connected=False
    with pytest.raises(DomainError):r.register(NS(world_uuid='w',incarnation=1),{})
    current=r.register(NS(world_uuid='w',incarnation=2),dict(ready=True))
    current.reconciled=False
    assert not r.listing()[0]['ready']
    current.reconciled=True
    assert r.listing()[0]['ready']


def test_superseded_link_cannot_leave_pending_calls_or_commands():
    async def run():
        r=Registry();w=r.register(NS(world_uuid='w',incarnation=1),{})
        future=asyncio.get_running_loop().create_future();w.pending['id']=future
        w.queue.put_nowait('old command')
        r.register(NS(world_uuid='w',incarnation=2),{})
        with pytest.raises(DomainError,match='OUTCOME_UNKNOWN'):await future
        assert not w.connected and w.queue.get_nowait() is None and w.queue.empty()
    asyncio.run(run())


def test_retains_matching_leases_and_removes_expired_missing_or_old_generation():
    s=Sessions();a=s.acquire(s.actors,('w','a'),'mcp');s.acquire(s.actors,('w','gone'),'gym')
    other=s.acquire(s.actors,('other','a'),'other')
    env=s.acquire(s.environments,'w','job')
    w=NS(world_uuid='w',info=dict(actors=[dict(actor_uuid='a',actor_session_id=a['session_id']),
        dict(actor_uuid='orphan',actor_session_id='unknown')]))
    assert [a['actor_uuid'] for a in retain(s,w)]==['orphan']
    assert ('w','gone') not in s.actors and s.environments['w']==env
    assert s.actors[('w','a')]==a
    retain(s,w,True)
    assert 'w' not in s.environments and list(s.actors)==[('other','a')]
    assert s.actors[('other','a')]==other
