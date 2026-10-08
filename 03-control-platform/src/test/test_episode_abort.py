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
        await registry.close()
        restored=Registry(tmp_path/'cursor.txt')
        assert restored.episodes.items['w',1,'old']==result
    asyncio.run(run())


def test_reset_publishes_new_status_and_preserves_old_episode(tmp_path):
    from mc_platform.snapshot_update import update
    async def run():
        registry=Registry(tmp_path/'cursor.txt')
        world=registry.register(NS(world_uuid='w',incarnation=1),dict(episode_id='old',tick=37))
        assert world.info['episode_status']=='RUNNING'
        observation=dict(episode_id='new',tick=0)
        update(registry,world,observation)
        assert registry.episodes.items['w',1,'old']['status']=='ABORTED'
        assert observation['episode_status']==world.info['episode_status']=='RUNNING'
        final=dict(episode_id='new',tick=7)
        update(registry,world,final,dict(terminated=True,end_reason='SUCCESS'))
        assert final['episode_status']==world.info['episode_status']=='TERMINATED'
        observed=dict(episode_id='new',tick=7);update(registry,world,observed)
        assert observed['episode_status']=='TERMINATED'
        reset=dict(episode_id='next',tick=0);update(registry,world,reset)
        assert reset['episode_status']==world.info['episode_status']=='RUNNING'
        assert registry.episodes.items['w',1,'new']['status']=='TERMINATED'
        await registry.close()
    asyncio.run(run())
