import json,shutil
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/player-native-reference';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'player_native')
    result=probe.wait(probe.start('immediate'))
    assert result['status']=='PASS' and len(result['rows'])==13,result
    print('NATIVE_PLAYER_BLOCK_WORLD_LIFE_REFERENCE_PASS',flush=True)
finally:
    if probe:
        probe.close()
        path=probe.run/'domain-events.jsonl'
        if path.exists():shutil.copy2(path,folder/path.name)
    if previous.get('running'):
        print('B_RESTORED',manager.start('b',25566,previous.get('composition','full'))['incarnation'],flush=True)
