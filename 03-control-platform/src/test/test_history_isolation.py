import asyncio,threading
from types import SimpleNamespace as NS
from mc_contracts.models import Request
from mc_platform.history import History
from mc_platform.request_log import recorded


def test_slow_world_history_does_not_block_other_world_or_duplicate(tmp_path):
    async def scenario():
        entered,release=threading.Event(),threading.Event()
        class SlowHistory(History):
            def finish(self,key,value):
                if key[0]=='a':
                    entered.set()
                    assert release.wait(3),'event loop could not release writer'
                super().finish(key,value)
        h=SlowHistory(tmp_path/'ops.sqlite3');applied=[]
        async def execute(request,operation):
            applied.append((request.world_uuid,request.request_id));return dict(code='OK')
        c=NS(history=h,requests={},execute=execute,registry=NS(worlds={}))
        def request(world,index):return Request(world_uuid=world,incarnation=1,episode_id='e',request_id=str(index))
        a=request('a',1);pending=asyncio.create_task(recorded(c,a,'SetConfig'))
        try:
            assert await asyncio.to_thread(entered.wait,2)
            for index in range(10):
                result=await asyncio.wait_for(recorded(c,request('b',index),'SetConfig'),.5)
                assert result['code']=='OK'
                assert await asyncio.wait_for(recorded(c,request('heartbeat',index),'Heartbeat'),.5)==result
            assert not pending.done()
            retries=[asyncio.create_task(recorded(c,a,'SetConfig')) for _ in range(3)]
        finally:release.set()
        assert await pending==dict(code='OK')
        assert all(r==dict(code='OK') for r in await asyncio.gather(*retries))
        assert applied.count(('a','1'))==1
        reopened=History(tmp_path/'ops.sqlite3')
        assert reopened.get(('a',1,'1'))==dict(code='OK')
        assert sum(w=='b' for w,_ in applied)==10
    asyncio.run(scenario())
