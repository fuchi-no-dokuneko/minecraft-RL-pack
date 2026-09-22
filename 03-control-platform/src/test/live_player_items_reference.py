import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/player-items-reference';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'player_items')
    result=probe.wait(probe.start('immediate'))
    assert result['status']=='PASS' and len(result['rows'])==8,result
    print('NATIVE_PLAYER_R_S_INVENTORY_TEMPLATE_REFERENCE_PASS',flush=True)
finally:
    if probe:probe.close()
    if previous.get('running'):
        print('B_RESTORED',manager.start('b',25566,previous.get('composition','full'))['incarnation'],flush=True)
