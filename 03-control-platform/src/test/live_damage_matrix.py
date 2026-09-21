import json
import subprocess
import sys
from pathlib import Path

root=Path('fan-out/damage-acceptance');root.mkdir(exist_ok=True)
cases=['melee','arrow','potion','tnt','lives','pages','fire']
out={'status':'RUNNING','cases':[]}
try:
    for name in cases:
        script=Path(__file__).with_name('live_damage_'+name+'.py')
        with (root/(name+'.log')).open('w') as log:
            run=subprocess.run([sys.executable,str(script)],stdout=log,stderr=subprocess.STDOUT,timeout=180)
        evidence=Path('fan-out')/('damage-'+name+'-native.json')
        if evidence.exists():
            (root/(name+'.json')).write_bytes(evidence.read_bytes())
        out['cases'].append(dict(case=name,exit_code=run.returncode,log=str(root/(name+'.log')),
            trace=str(root/(name+'.json'))))
        assert run.returncode==0,out['cases'][-1]
        print('DAMAGE_MATRIX',name,'PASS',flush=True)
    out['status']='PASS'
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:(root/'result.json').write_text(json.dumps(out,indent=2))
