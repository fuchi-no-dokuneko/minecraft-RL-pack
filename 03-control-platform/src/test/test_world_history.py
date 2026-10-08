import asyncio
from types import SimpleNamespace as NS
from mc_platform.history import History
from mc_platform.world_history import WorldHistory


def test_world_shards_preserve_legacy_pending_retention_and_reopen(tmp_path):
    async def scenario():
        path=tmp_path/'operations.sqlite3';old=History(path)
        key=('a',1,'old');old.begin(key);old.finish(key,dict(code='OK',tick=4))
        old.begin(('a',1,'pending'));old.db.close()
        h=WorldHistory(path,result_limit=2)
        try:
            assert await h.run('get',key)==dict(code='OK',tick=4)
            assert (await h.run('lookup','a','pending'))['status']=='OUTCOME_UNKNOWN'
            for world in ('a','b'):
                for i in range(64):
                    k=(world,2,str(i));await h.run('begin',k)
                    await h.run('finish',k,dict(code='OK',world=world))
                    await h.run('maintain',NS(world_uuid=world,incarnation=2))
            assert h.shard('a')._path!=h.shard('b')._path
        finally:await asyncio.to_thread(h.close)
        h=WorldHistory(path,result_limit=2)
        try:
            for world in ('a','b'):
                assert (await h.run('get',(world,2,'0')))['code']=='STALE_REQUEST'
                assert (await h.run('lookup',world,'63'))['result']['world']==world
            assert (await h.run('lookup','a','old'))['result']['tick']==4
            assert (await h.run('get',('a',1,'pending')))['code']=='OUTCOME_UNKNOWN'
        finally:await asyncio.to_thread(h.close)
    asyncio.run(scenario())
