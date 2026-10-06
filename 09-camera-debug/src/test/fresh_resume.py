"""Resume dependency/bootstrap checks in the already-built fresh directory."""
import json,os,subprocess,time
from pathlib import Path
from fresh_python import python_build

root=Path.cwd();out=root/os.environ.get('MC_FRESH_EVIDENCE','fan-out/uat20261006-run/fresh')
report=json.loads((out/'result.json').read_text());target=Path(report['commands'][0]['cwd'])
assert all(any(c['label']==m and c['exit_code']==0 for c in report['commands'])
    for m in ['02-minecraft-runtime','06-camera-runtime','09-camera-debug'])
env=dict(os.environ,UV_CACHE_DIR=str(root/'.local-tool/uv-cache'))

def run(label,args,cwd=target,extra=None):
    started=time.time();logfile=out/('resume-'+label+'.log')
    with logfile.open('w') as log:
        result=subprocess.run(list(map(str,args)),cwd=cwd,env=dict(env,**(extra or {})),stdout=log,stderr=subprocess.STDOUT)
    row=dict(label=label,argv=list(map(str,args)),cwd=str(cwd),exit_code=result.returncode,
        seconds=time.time()-started,log=str(logfile))
    report['commands'].append(row);(out/'resume-result.json').write_text(json.dumps(report,indent=2))
    print(label,result.returncode,flush=True);assert result.returncode==0,row

try:
    python_build(root,target,out,run)
    for app in ['01-contracts-sdk','07-webui']:
        run(app+'-npm',['npm','ci','--offline','--cache',root/'.local-tool/npm-cache','--no-audit','--no-fund'],target/app)
    run('typescript-bindings',['bash',target/'01-contracts-sdk/generate-typescript.sh'])
    run('webui',['npm','run','build'],target/'07-webui')
    run('python-checks',[target/'03-control-platform/.local-tool-app/venv/bin/python','-m','pytest','-q',
        target/'03-control-platform/src/test/test_tasks.py',target/'09-camera-debug/src/test/test_debug_view.py'],
        extra=dict(PYTHONPATH=str(target/'01-contracts-sdk/.local-tool-app/generated')))
    report.pop('error',None);report['status']='PASS'
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:(out/'resume-result.json').write_text(json.dumps(report,indent=2))
