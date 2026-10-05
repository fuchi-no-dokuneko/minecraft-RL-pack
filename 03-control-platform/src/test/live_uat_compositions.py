import json,subprocess,sys
from pathlib import Path
from mc_platform.instances import InstanceManager

root=Path.cwd();manager=InstanceManager(root);prior=manager.status('a');out={}
try:
    manager.stop('a')
    out['control_a']=manager.start('a',prior['port'],'control',settings=prior.get('settings'))
    subprocess.run([sys.executable,str(Path(__file__).with_name('live_capability_matrix.py'))],check=True)
    out['status']='PASS'
finally:
    manager.stop('a')
    out['restored_a']=manager.start('a',prior['port'],prior['composition'],settings=prior.get('settings'))
    Path('fan-out/uat-compositions.json').write_text(json.dumps(out,indent=2))
