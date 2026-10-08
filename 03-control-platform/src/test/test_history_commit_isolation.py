import asyncio,threading
from types import SimpleNamespace as NS
from mc_contracts.models import Request
from mc_platform.world_history import WorldHistory
from mc_platform.request_log import recorded


def test_blocked_sqlite_transaction_preserves_other_world_and_heartbeats(tmp_path):
    async def scenario():
        entered,release=threading.Event(),threading.Event()
        h=WorldHistory(tmp_path/'operations.sqlite3');store=h.shard('a')
        finish=store.finish
        def blocked(key,value):
            if key[0]!='a':return finish(key,value)
            with store._writes:
                store.db.execute('UPDATE operations SET result=NULL WHERE world=?',('a',))
                entered.set();assert release.wait(4),'writer not released'
                finish(key,value)
        store.finish=blocked
        applied=[]
        async def execute(request,operation):
            applied.append((request.world_uuid,operation));return dict(code='OK')
        c=NS(history=h,requests={},execute=execute,registry=NS(worlds={}))
        def req(w,i):return Request(world_uuid=w,incarnation=1,episode_id='e',request_id=i)
        a=asyncio.create_task(recorded(c,req('a','one'),'SetConfig'))
        queued=None
        try:
            assert await asyncio.to_thread(entered.wait,2)
            queued=asyncio.create_task(recorded(c,req('a','two'),'SetConfig'))
            await asyncio.sleep(.03)
            for i in range(3):
                for world in ('a','b'):
                    assert (await asyncio.wait_for(recorded(c,req(world,'hb'+str(i)),'Heartbeat'),.5))['code']=='OK'
                assert (await asyncio.wait_for(recorded(c,req('b',str(i)),'SetConfig'),.5))['code']=='OK'
            assert not a.done()
        finally:
            release.set();await a
            if queued:await queued
            await asyncio.to_thread(h.close)
        assert len([w for w,op in applied if w=='b' and op=='SetConfig'])==3
    asyncio.run(scenario())
