import asyncio,threading,time
from pathlib import Path
from types import SimpleNamespace as NS
from mc_contracts.models import Request
from mc_platform.control import Control
from mc_platform.state import Registry
from mc_platform.world_history import WorldHistory


def test_episode_disk_stall_preserves_other_world_and_heartbeat(tmp_path,monkeypatch):
    async def run():
        registry=Registry(tmp_path/'cursor.txt');history=WorldHistory(tmp_path/'ops.sqlite3')
        worlds={key:registry.register(NS(world_uuid=key,incarnation=1),dict(episode_id='e',tick=0)) for key in ('a','b')}
        if hasattr(registry,'flush'):
            for key in worlds:await registry.flush(key)
        entered,release=threading.Event(),threading.Event();write=Path.write_text
        def slow(path,text,*args,**kwargs):
            if '"world_uuid": "a"' in text and not entered.is_set():
                entered.set();assert release.wait(2)
            return write(path,text,*args,**kwargs)
        monkeypatch.setattr(Path,'write_text',slow)
        control=Control(registry,None,None,history);completed={};start=time.monotonic()
        async def execute(request,operation):
            if operation!='Heartbeat':registry.episodes.set(worlds[request.world_uuid],'TERMINATED','SUCCESS')
            return dict(code='OK',actual_ticks=1)
        control.execute=execute
        async def call(world,key,operation):
            request=Request(world_uuid=world,incarnation=1,episode_id='e',request_id=key)
            result=await control.call(request,operation);assert result['code']=='OK'
            completed[key]=time.monotonic()-start
        timer=threading.Timer(.6,release.set);timer.start()
        try:
            a=asyncio.create_task(call('a','a','Step'))
            assert await asyncio.to_thread(entered.wait,1)
            await asyncio.gather(call('b','b','Step'),call('a','hb','Heartbeat'))
            assert completed['b']<.3 and completed['hb']<.3,completed
            assert not a.done()
            print('METADATA_ISOLATION_SECONDS',completed)
        finally:
            release.set();timer.join();await a
            if hasattr(registry,'close'):await registry.close()
            await asyncio.to_thread(history.close)
        restored=Registry(tmp_path/'cursor.txt')
        assert all(restored.episodes.items[key,1,'e']['status']=='TERMINATED' for key in worlds)
        if hasattr(restored,'close'):await restored.close()
    asyncio.run(run())
