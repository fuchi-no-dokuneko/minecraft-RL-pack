import asyncio
from types import SimpleNamespace as NS
import pytest
from mc_contracts.errors import DomainError
from mc_platform.state import Registry


def register(registry,incarnation,episode='old'):
    return registry.register(NS(world_uuid='w',incarnation=incarnation),
        dict(episode_id=episode,tick=37))


def test_platform_restart_supersedes_persisted_running_episode(tmp_path):
    async def run():
        path=tmp_path/'cursor.txt'
        first=Registry(path);register(first,7)
        await first.flush('w');await first.close()
        second=Registry(path)
        try:
            register(second,8,'new');await second.flush('w')
            assert second.episodes.items['w',7,'old']['status']=='ABORTED'
            assert second.episodes.items['w',8,'new']['status']=='RUNNING'
            events=[e for e in second.events if e['event_type']=='EPISODE_ABORTED']
            assert [(e['incarnation'],e['episode_id'],e['tick']) for e in events]==[(7,'old',37)]
        finally:await second.close()
        third=Registry(path)
        try:assert third.episodes.items['w',7,'old']['status']=='ABORTED'
        finally:await third.close()
    asyncio.run(run())


def test_restart_rejects_old_generation_but_allows_same_process(tmp_path):
    async def run():
        path=tmp_path/'cursor.txt'
        first=Registry(path);register(first,7)
        await first.flush('w');await first.close()
        second=Registry(path)
        try:
            with pytest.raises(DomainError,match='CONTROL_CONFLICT'):register(second,6)
            world=register(second,7)
            assert world.info['episode_status']=='RUNNING'
            assert not any(e['event_type']=='EPISODE_ABORTED' for e in second.events)
        finally:await second.close()
    asyncio.run(run())
