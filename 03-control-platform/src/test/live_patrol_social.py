from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/patrol-social';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'patrol')
    name='patrol-reference-result.json';(probe.run/name).unlink(missing_ok=True)
    probe.start('immediate');result=probe.wait(name)
    assert result['status']=='PASS',result
    assert len(result['cases'])==18 and all(row['equal'] for row in result['cases'])
    print('NATIVE_PATROL_VANILLA_REPUTATION_ANGER_18_CASES_PASS',flush=True)
finally:
    if probe is not None:probe.close()
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
