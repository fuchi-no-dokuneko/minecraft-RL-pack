from types import SimpleNamespace as NS
from mc_platform.state import Registry
from mc_platform.snapshot_update import update


def test_failed_reset_marks_new_episode_aborted_and_unavailable():
    registry=Registry()
    world=registry.register(NS(world_uuid='w',incarnation=1),dict(episode_id='old',tick=10,ready=True))
    state=dict(episode_id='partial',tick=0,ready=False,state_valid=False,fault='RESET_FAILED')
    update(registry,world,state)
    assert world.info['episode_status']=='ABORTED' and not world.info['ready']
    assert state['episode_status']=='ABORTED'
    assert registry.episodes.items[('w',1,'old')]['status']=='ABORTED'
    assert registry.episodes.items[('w',1,'partial')]['reason']=='RESET_FAILED'
