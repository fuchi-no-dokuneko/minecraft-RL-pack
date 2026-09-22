from pathlib import Path
import shutil
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/player-timed-reference';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'player_timed')
    result=probe.wait(probe.start('immediate'))
    assert result['status']=='PASS' and len(result['cases'])==8,result
    print('NATIVE_PLAYER_COMBAT_MINING_TICK_REFERENCE_PASS',flush=True)
finally:
    if probe:
        probe.close()
        for path in probe.run.glob('player_timed-*.jsonl'):shutil.copy2(path,folder/path.name)
        path=probe.run/'domain-events.jsonl'
        if path.exists():shutil.copy2(path,folder/path.name)
    if previous.get('running'):
        print('B_RESTORED',manager.start('b',25566,previous.get('composition','full'))['incarnation'],flush=True)
