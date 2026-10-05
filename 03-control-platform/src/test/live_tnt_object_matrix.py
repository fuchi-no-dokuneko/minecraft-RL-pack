import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/tnt-object-matrix';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'tnt_objects')
    result=probe.wait(probe.start('immediate'))
    assert result['status']=='PASS' and len(result['cases'])==28,result
    print('NATIVE_TNT_14_ENTITY_KINDS_TWO_SPEEDS_PASS',flush=True)
finally:
    if probe:probe.close()
    if previous.get('running'):
        print('B_RESTORED',manager.start('b',previous['port'],previous['composition'],
            settings=previous.get('settings'))['incarnation'],flush=True)
