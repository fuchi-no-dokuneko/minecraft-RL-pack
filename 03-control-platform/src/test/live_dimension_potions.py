from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/dimension-potions';folder.mkdir(exist_ok=True)
manager.stop('b');probe=None
try:
    probe=AutomationProcess(folder,'potion_dimensions')
    result=probe.wait(probe.start('immediate'))
    assert result['status']=='PASS',result
    assert len(result['cases'])==5 and all(row['pass'] for row in result['cases'])
    print('NATIVE_DIMENSION_POTIONS_FIVE_CASES_PASS',flush=True)
finally:
    if probe is not None:probe.close()
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
