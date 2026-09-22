from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/potion-switch-reference';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'potion_switch')
    result=probe.wait(probe.start('immediate'))
    assert result['status']=='PASS',result
    assert result['projectiles']['actor']==result['projectiles']['reference']
    assert result['inventory_before']==result['inventory_after'] and result['tick']==0
    print('NATIVE_DISABLED_TRAINING_POTIONS_VANILLA_REFERENCE_PASS',flush=True)
finally:
    if probe is not None:probe.close()
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
