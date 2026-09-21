import json,os,shutil,subprocess,time
from pathlib import Path


root=Path.cwd();out=root/'fan-out/six-source-run';out.mkdir(exist_ok=True)
archive=out/'previous';archive.mkdir(exist_ok=True)
for source in ('native','gym','mcp','program','deployment','builtin'):
    p=root/'fan-out'/(source+'-revive-parity-result.json')
    if p.exists() and not (archive/p.name).exists():shutil.copy2(p,archive/p.name)
modules={'03':'03-control-platform','04':'04-rl-toolkit','05':'05-mcp-gateway','06':'06-camera-runtime'}
commands=[('06','live_native_revive_parity.py',[]),('04','live_revive_parity.py',[]),
    ('05','live_revive_parity.py',[]),('03','live_program_revive_parity.py',[]),
    ('04','live_deployed_revive_parity.py',[]),('03','live_builtin_revive_parity.py',[]),
    ('03','compare_revive_parity.py',['native','gym','mcp','program','deployment']),('03','compare_six_sources.py',[])]
env=dict(os.environ,PYTHONPATH=os.pathsep.join(str(root/m/'src/test') for m in modules.values()))
records=[];status='RUNNING'
try:
    for index,(module,script,args) in enumerate(commands,1):
        app=root/modules[module];command=[str(app/'.local-tool-app/venv/bin/python'),str(app/'src/test'/script),*args]
        log=out/f'{index:02}-{script}.log';start=time.monotonic()
        with log.open('wb') as f:r=subprocess.run(command,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=240)
        records.append(dict(command=command,log=str(log.relative_to(root)),exit_code=r.returncode,seconds=time.monotonic()-start))
        print(index,script,r.returncode,flush=True)
        if r.returncode:raise RuntimeError(('PARITY_CASE_FAILED',script,r.returncode))
    status='PASS'
except BaseException:
    status='FAIL';raise
finally:
    (out/'run.json').write_text(json.dumps(dict(status=status,commands=records),indent=2))
