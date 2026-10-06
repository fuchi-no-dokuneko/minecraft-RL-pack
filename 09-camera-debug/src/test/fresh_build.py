"""Build an independent source directory using recorded native dependencies."""
import hashlib,json,os,shutil,subprocess,time
from pathlib import Path
from fresh_python import python_build
from fresh_locks import gradle_locks,verify_loom

root=Path.cwd();target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft/debug-uat-20261006')/('fresh-build-'+str(int(time.time())))
target.mkdir(exist_ok=False);out=root/os.environ.get('MC_FRESH_EVIDENCE','fan-out/uat20261006-run/fresh');out.mkdir(exist_ok=True)
report=dict(source_commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),sources={},commands=[])
names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z']).decode().split('\0')
for name in sorted(set(filter(None,names))):
    source=root/name
    if not source.is_file():continue
    if name.startswith(('example-mvp/','dev-log/','fan-in/','fan-out/')):continue
    if len(source.relative_to(root).parts)>1 and source.relative_to(root).parts[1]=='data':continue
    dest=target/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,dest)
    report['sources'][name]=hashlib.sha256(source.read_bytes()).hexdigest()
(target/'.local-tool').symlink_to(root/'.local-tool',target_is_directory=True)
lock=target/'dependency-lock.gradle';lock.write_text('allprojects { dependencyLocking { lockAllConfigurations() } }\n')
report['locks']=gradle_locks(root,target)
env=dict(os.environ,UV_CACHE_DIR=str(root/'.local-tool/uv-cache'))

def run(label,args,cwd=target,extra=None):
    started=time.time()
    with (out/(label+'.log')).open('w') as log:
        result=subprocess.run(list(map(str,args)),cwd=cwd,env=dict(env,**(extra or {})),stdout=log,stderr=subprocess.STDOUT)
    row=dict(label=label,argv=list(map(str,args)),cwd=str(cwd),exit_code=result.returncode,seconds=time.time()-started)
    report['commands'].append(row);(out/'result.json').write_text(json.dumps(report,indent=2))
    print(label,result.returncode,flush=True);assert result.returncode==0,row

try:
    for app in ['02-minecraft-runtime','06-camera-runtime','09-camera-debug']:
        run(app,[target/app/'build.sh','build','--offline','--init-script',lock,'--dependency-verification','strict'])
        verify_loom(target,app,out)
    python_build(root,target,out,run)
    for app in ['01-contracts-sdk','07-webui']:
        run(app+'-npm',['npm','ci','--offline','--cache',root/'.local-tool/npm-cache','--no-audit','--no-fund'],target/app)
    run('typescript-bindings',['bash',target/'01-contracts-sdk/generate-typescript.sh'])
    run('webui',['npm','run','build'],target/'07-webui')
    report['status']='PASS'
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:(out/'result.json').write_text(json.dumps(report,indent=2))
