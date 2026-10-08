import asyncio,sqlite3
from types import SimpleNamespace as NS
import httpx
from mc_contracts.models import Request
from mc_platform.api import application
from mc_platform.control import Control
from mc_platform.history import History
from mc_platform.state import Registry


def test_sql_commit_failure_keeps_identity_and_truthful_outcome(tmp_path):
    async def run():
        history=History(tmp_path/'ops.sqlite3')
        history.db.execute("CREATE TRIGGER fail_result BEFORE UPDATE ON operations BEGIN SELECT RAISE(ABORT,'injected result write'); END")
        registry=Registry();control=Control(registry,None,None,history);applied=[]
        async def execute(request,operation):
            applied.append(request.request_id)
            return dict(code='OK',actual_ticks=10,tick_start=0,tick_end=10)
        control.execute=execute
        transport=httpx.ASGITransport(app=application(registry,control),raise_app_exceptions=False)
        request=Request(world_uuid='w',incarnation=1,episode_id='e',request_id='stable')
        async with httpx.AsyncClient(transport=transport,base_url='http://test') as client:
            replies=[]
            for _ in range(3):
                response=await client.post('/api/worlds/w/Step',json=request.model_dump())
                assert response.status_code==200,response.text
                replies.append(response.json())
            value=replies[0]
            assert value['code']=='OUTCOME_UNKNOWN' and value['sampling']=='discard'
            assert value['actual_ticks']==10 and value['tick_end']==10
            assert replies==[value]*3 and applied==['stable']
            lookup=(await client.get('/api/operations/w/stable')).json()
            assert lookup['status']=='OUTCOME_UNKNOWN'
        assert History(tmp_path/'ops.sqlite3').get(('w',1,'stable'))['code']=='OUTCOME_UNKNOWN'
    asyncio.run(run())
