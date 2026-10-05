"""Build the native runtime, observer and debug JAR with retained command logs."""
import json,subprocess,time
from pathlib import Path

root=Path(__file__).resolve().parents[3]
out=root/'fan-out/uat20261006-run/build'
out.mkdir(parents=True,exist_ok=True)
results=[]
for app in ['02-minecraft-runtime','06-camera-runtime','09-camera-debug']:
    cmd=[str(root/app/'build.sh'),'build','--offline']
    started=time.time()
    with (out/(app+'.log')).open('w') as log:
        run=subprocess.run(cmd,cwd=root,stdout=log,stderr=subprocess.STDOUT)
    results.append(dict(module=app,argv=cmd,exit_code=run.returncode,seconds=time.time()-started))
    (out/'result.json').write_text(json.dumps(results,indent=2))
    print(app,run.returncode,flush=True)
    if run.returncode:raise SystemExit(run.returncode)
