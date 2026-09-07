import json,subprocess,time
from closure_common import ROOT,OUT,digest

def entry(p):
    p=ROOT/p
    return {'path':str(p.relative_to(ROOT)),'sha256':digest(p),'bytes':p.stat().st_size}

result={
 'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
 'sealed_at_unix':time.time(),'state':'SEALED_FOR_FRESH_REBUILD',
 'selected':{'minecraft':'1.21.1','yarn':'1.21.1+build.3','loom':'1.10.5',
  'fabric_loader':'0.16.14','fabric_api':'0.116.17+1.21.1','gradle':'8.12',
  'jdk':'Temurin 21.0.8+9','python':'3.12.3','uv':'0.8.17','worldedit':'7.3.8+6939-7d32b45',
  'worldedit_commit':'7d32b456e7c3237a70e19cca129e51b790c33b73',
  'craftground_commit':'18eba01a87a8481bc4fbb54b42fee1428c0c3719',
  'craftground_scope':'capture-only fork; own Fabric server barrier and file-backed shared memory'},
 'dependencies':[entry(p) for p in ['uv.lock','mod/gradle.lockfile',
  'mod/gradle/verification-metadata.xml','mod/gradle/wrapper/gradle-wrapper.properties',
  'mod/gradle/wrapper/gradle-wrapper.jar','mod/gradle/loom-content-lock.json.gz','client-browser/package-lock.json']],
 'manifests':{n:entry('evidence/closure/'+n+'.json.gz')
  for n in ['sources','assets','installed-inputs','platform']},
 'mod_jar':entry('mod/build/libs/minecraft-rl-0.1.0.jar'),
 'candidates':entry('evidence/preflight/build-candidates.json'),
 'reproduction':{'command':'./run-python tools/fresh-prepare.py fresh-build/locked',
  'platform':'new working directory on this Ubuntu installation',
  'cache_policy':'verified local toolchains and download caches may be reused',
  'report':'evidence/closure/fresh-result.json'},
 'authorization':{'eula_accepted':True,'sudo_calls':0,'docker_calls':0,'ipv4_only':True}}
(ROOT/'versions.lock.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'source_commit':result['source_commit'],'lock_sha256':digest(ROOT/'versions.lock.json')}))
