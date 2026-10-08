import asyncio
from pathlib import Path
import pytest
from mc_platform.episode_store import EpisodeStore


@pytest.mark.parametrize('newer',[False,True])
def test_recovery_retains_pending_rows_through_shutdown(tmp_path,monkeypatch,newer):
    async def run():
        store=EpisodeStore(tmp_path/'episodes.json');replace=Path.replace;attempts=[]
        def fail_once(path,target):
            attempts.append(str(target))
            if len(attempts)==1:raise OSError('temporary rename fault')
            return replace(path,target)
        monkeypatch.setattr(Path,'replace',fail_once)
        old=[dict(world_uuid='w',status='RUNNING')]
        final=[dict(world_uuid='w',status='TERMINATED')] if newer else old
        store.submit('w',old)
        with pytest.raises(OSError):await store.tasks['w']
        if newer:store.submit('w',final)
        await store.close()
        assert store.read()==final
    asyncio.run(run())


def test_permanent_failure_is_bounded_and_reported_at_close(tmp_path,monkeypatch):
    async def run():
        store=EpisodeStore(tmp_path/'episodes.json');attempts=[]
        def fail(*args):attempts.append(1);raise OSError('storage unavailable')
        monkeypatch.setattr(store,'write',fail)
        store.submit('w',[dict(world_uuid='w')])
        with pytest.raises(OSError):await store.tasks['w']
        with pytest.raises(OSError):await asyncio.wait_for(store.close(),1)
        assert len(attempts)<=3,'unbounded failure retries'
    asyncio.run(run())
