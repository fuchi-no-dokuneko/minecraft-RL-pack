import asyncio
from types import SimpleNamespace as NS
from mc_platform.state import Registry


def test_incarnation_replacement_records_old_episode_not_new_job(tmp_path):
    async def run():
        registry=Registry(tmp_path/'cursor.txt')
        old=registry.register(NS(world_uuid='w',incarnation=1),dict(episode_id='old',tick=37))
        registry.register(NS(world_uuid='w',incarnation=2),dict(episode_id='new',tick=0))
        result=registry.episodes.items['w',1,'old']
        assert result['status']=='ABORTED' and result['tick']==37
        assert registry.episodes.items['w',2,'new']['status']=='RUNNING'
        events=[e for e in registry.events if e['event_type']=='EPISODE_ABORTED']
        assert len(events)==1 and events[0]['episode_id']=='old' and events[0]['incarnation']==1
        assert not old.connected
        restored=Registry(tmp_path/'cursor.txt')
        assert restored.episodes.items['w',1,'old']==result
    asyncio.run(run())
