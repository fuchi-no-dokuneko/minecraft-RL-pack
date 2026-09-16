import asyncio
from types import SimpleNamespace
from mc_contracts.models import Request
from mc_platform.history import History
from mc_platform.history_retention import retain
from mc_platform.request_log import recorded


def test_expired_and_concurrent_retries_cannot_execute_again():
    async def scenario():
        h=History(result_limit=2);applied=[]
        async def execute(request,operation):
            applied.append(request.request_id)
            return dict(code='OK',count=len(applied))
        c=SimpleNamespace(history=h,requests={},execute=execute,
            registry=SimpleNamespace(worlds={}))
        requests=[Request(world_uuid='world',incarnation=1,episode_id='episode',request_id=str(i)) for i in range(6)]
        for request in requests:await recorded(c,request,'SetConfig')
        retain(h.db,'world',1,2);c.requests.clear()
        results=await asyncio.gather(*(recorded(c,requests[0],'SetConfig') for _ in range(3)))
        assert all(r['code']=='STALE_REQUEST' for r in results)
        assert await recorded(c,requests[-1],'SetConfig')==dict(code='OK',count=6)
        assert len(applied)==6
    asyncio.run(scenario())


def test_read_queries_and_heartbeats_do_not_create_durable_results():
    async def scenario():
        h=History()
        async def execute(request,operation):return dict(code='OK')
        c=SimpleNamespace(history=h,requests={},execute=execute)
        for operation in ('Observe','GetEvents','GetRegionSnapshot','Heartbeat'):
            request=Request(world_uuid='world',incarnation=1,episode_id='episode',request_id=operation)
            assert await recorded(c,request,operation)==dict(code='OK')
            assert h.get(('world',1,operation)) is None
        assert h.db.execute('SELECT count(*) FROM operations').fetchone()[0]==0
    asyncio.run(scenario())
