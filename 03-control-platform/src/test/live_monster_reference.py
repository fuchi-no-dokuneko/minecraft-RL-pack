import json,shutil
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out/monster-reference';folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,'monster')
    rows=probe.wait(probe.start('immediate'))
    failures=[dict(species=r['species'],case=r['case'],ticks=len(r['differences'])) for r in rows if r['differences']]
    result=dict(status='FAIL' if failures else 'PASS',cases=len(rows),differences=failures)
    (folder/'result.json').write_text(json.dumps(result,indent=2))
    assert len(rows)==8 and not failures,result
    print('NATIVE_FOUR_MONSTER_REFERENCE_MATRIX_PASS',flush=True)
finally:
    if probe is not None:
        probe.close()
        for path in probe.run.glob('monster-*.json*'):shutil.copy2(path,folder/path.name)
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
