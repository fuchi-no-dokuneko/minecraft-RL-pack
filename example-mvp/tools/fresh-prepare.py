import gzip,json,os,shutil,subprocess,sys
from pathlib import Path
from closure_common import ROOT,digest

lock=json.loads((ROOT/'versions.lock.json').read_text())
target=(ROOT/sys.argv[1]).resolve()
if not target.is_relative_to(ROOT/'fresh-build') or target.exists():raise ValueError('FRESH_TARGET_REQUIRED')
for ref in [*lock['dependencies'],*lock['manifests'].values(),lock['mod_jar']]:
    assert digest(ROOT/ref['path'])==ref['sha256'],ref
installed=json.load(gzip.open(ROOT/lock['manifests']['installed-inputs']['path'],'rt'))
for name,ref in installed.items():assert digest(ROOT/name)==ref['sha256'],name
target.parent.mkdir(exist_ok=True)
subprocess.run(['git','worktree','add','--detach',str(target),lock['source_commit']],cwd=ROOT,check=True)
for name in ['jdk','bin','gradle-cache','uv-cache','downloads']:
    p=target/'.local-tool'/name;p.parent.mkdir(exist_ok=True);p.symlink_to(ROOT/'.local-tool'/name)
app=target/'mod/.local-tool-app';app.mkdir(parents=True)
for name in ['fabric-server.jar','fabric-api.jar','worldedit.jar']:
    shutil.copy2(ROOT/'mod/.local-tool-app'/name,app/name)
(app/'launcher-cache').symlink_to(ROOT/'mod/.local-tool-app/launcher-cache')
shutil.copy2(ROOT/'versions.lock.json',target/'versions.lock.json')
for ref in lock['manifests'].values():
    p=target/ref['path'];p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/ref['path'],p)
print(json.dumps({'created':str(target),'source_commit':lock['source_commit'],'cached_inputs_verified':len(installed)}))
env=os.environ.copy();env['npm_config_cache']=str(ROOT/'client-browser/.local-tool-app/npm-cache')
commands=[['./server/install-local.sh','--offline'],['./tools/certificate.sh'],
 ['./tools/build-mod.sh','--offline','--dependency-verification=strict','build'],
 ['./client-browser/install-local.sh','--offline'],['./client-observer/install-local.sh']]
for index,cmd in enumerate(commands):
    subprocess.run([sys.executable,str(ROOT/'tools/record.py'),f'fresh-build-{index}',*cmd],
      cwd=target,env=env,check=True)
assert digest(target/lock['mod_jar']['path'])==lock['mod_jar']['sha256'],'FRESH_JAR_DIFFERS'
print(json.dumps({'fresh_build':True,'jar_equal':True,'target':str(target)}))
