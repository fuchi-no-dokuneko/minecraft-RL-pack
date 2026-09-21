from pathlib import Path
from mc_platform.instances import InstanceManager
from portal_fixture import PortalWorld


def restart(t):
    old=dict(t.world);t.close()
    manager=InstanceManager(Path.cwd());manager.stop('a')
    started=manager.start('a',25565,'full')
    print('TERRAIN_RELOAD_STARTING',started['incarnation'],flush=True)
    t=PortalWorld('a','dimension-reset-reload-after')
    assert t.world['incarnation']==old['incarnation']+1
    assert t.world['episode_id']==old['episode_id'] and t.world['tick']==old['tick']
    assert t.world['load_kind']=='CLEAN_RELOAD'
    assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    return t
