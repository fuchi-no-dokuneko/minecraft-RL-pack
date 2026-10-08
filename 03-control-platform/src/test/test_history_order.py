import asyncio,threading
from types import SimpleNamespace as NS
from mc_contracts.models import Request
from mc_platform.history import History
from mc_platform.request_log import recorded


def test_persistence_delay_does_not_reorder_same_world_commands(tmp_path):
    async def scenario():
        entered,release=threading.Event(),threading.Event()
        class Delayed(History):
            def get(self,key):
                if key[2]=='first':
                    entered.set();assert release.wait(2)
                return super().get(key)
        h=Delayed(tmp_path/'history.sqlite3');order=[]
        async def execute(request,operation):
            order.append(request.request_id);await asyncio.sleep(0);return dict(code='OK')
        c=NS(history=h,requests={},execute=execute,registry=NS(worlds={}))
        def request(key):return Request(world_uuid='w',incarnation=1,episode_id='e',request_id=key)
        first=asyncio.create_task(recorded(c,request('first'),'SetConfig'))
        try:
            assert await asyncio.to_thread(entered.wait,1)
            second=asyncio.create_task(recorded(c,request('second'),'SetConfig'))
            await asyncio.sleep(.02);assert not order
        finally:release.set()
        await asyncio.gather(first,second)
        assert order==['first','second']
    asyncio.run(scenario())
