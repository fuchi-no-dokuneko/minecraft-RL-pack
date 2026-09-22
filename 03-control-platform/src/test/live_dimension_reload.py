from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/dimension-reload';folder.mkdir(exist_ok=True)
manager.stop('b');probe=None
try:
    probe=AutomationProcess(folder,'dimension_reload')
    saved=probe.wait(probe.start('save'))
    assert saved['tick']==1 and len(saved['potions'])==1
    assert saved['potions'][0]['dimension']=='minecraft:the_nether'
    human=next(a for a in saved['actors'] if a['species']=='human_r')
    assert human['dimension']=='minecraft:the_nether' and human['inventory']==17
    probe.close()
    result=probe.wait(probe.start('resume'))
    assert result['status']=='PASS',result
    assert result['before']==result['restored'] and result['after']['tick']==10
    print('NATIVE_DIMENSION_ACTOR_DEATH_POTION_RELOAD_PASS',flush=True)
finally:
    if probe is not None:probe.close()
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
