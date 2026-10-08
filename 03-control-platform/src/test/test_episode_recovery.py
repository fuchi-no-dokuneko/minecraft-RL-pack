import asyncio,json
from pathlib import Path
from types import SimpleNamespace as NS
import pytest
from mc_platform.state import Registry


def test_same_episode_recovers_after_one_metadata_rename_failure(tmp_path,monkeypatch):
    async def run():
        registry=Registry(tmp_path/'cursor.txt');replace=Path.replace;failures=[]
        def once(path,target):
            if Path(target).parent.name=='episodes.worlds' and not failures:
                failures.append(str(target));raise OSError('transient metadata rename failure')
            return replace(path,target)
        monkeypatch.setattr(Path,'replace',once)
        world=registry.register(NS(world_uuid='w',incarnation=1),dict(episode_id='e',tick=0))
        try:
            with pytest.raises(OSError):await registry.episodes.store.tasks['w']
            registry.episodes.set(world)
            await registry.flush('w')
            rows=json.loads(Path(failures[0]).read_text())
            assert rows==[dict(world_uuid='w',incarnation=1,episode_id='e',
                status='RUNNING',reason='',tick=0)]
            assert world.info['episode_status']=='RUNNING'
        finally:await registry.close()
    asyncio.run(run())
