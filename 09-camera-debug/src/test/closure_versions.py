"""Collect closure metadata from the tested workspace and independent build."""
import json,os,subprocess,time
from pathlib import Path
from closure_assets import inventory,sha
from closure_minecraft import write as minecraft_assets

root=Path.cwd();out=root/'fan-out/uat20261006-run/closure';out.mkdir(exist_ok=True)
result=dict(recorded_unix=time.time(),**inventory(root),tools={})
result['official_assets_lock']=minecraft_assets(root,out)
result['source_commit']=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
commands={'java':[root/'.local-tool/jdk/bin/java','-version'],
    'python':['python3','--version'],'uv':[root/'.local-tool/bin/uv','--version'],
    'node':['node','--version'],'npm':['npm','--version'],'git':['git','--version'],
    'kernel':['uname','-srmo'],'gpu_pci':['lspci','-nnk'],
    'packages':['dpkg-query','-W','-f=${Package}\t${Version}\n']}
for name,cmd in commands.items():
    run=subprocess.run(list(map(str,cmd)),capture_output=True,text=True)
    path=out/(name+'.txt');path.write_text(run.stdout+run.stderr)
    result['tools'][name]=dict(argv=list(map(str,cmd)),exit_code=run.returncode,
        output=str(path.relative_to(root)),sha256=sha(path))
result['os_release']=Path('/etc/os-release').read_text()
result['gradle_wrapper']=dict(line.split('=',1) for line in
    (root/'02-minecraft-runtime/gradle/wrapper/gradle-wrapper.properties').read_text().splitlines() if '=' in line)
fresh_dir=root/os.environ.get('MC_FRESH_EVIDENCE','fan-out/uat20261006-run/fresh-locked-retry')
fresh=json.loads((fresh_dir/'live-result.json').read_text())
result['fresh_build_evidence']=str((fresh_dir/'live-result.json').relative_to(root))
result['fresh_build_result']=fresh
result['dependency_locks']={}
for folder in ['gradle','python']:
    for path in (out/folder).rglob('*'):
        if path.is_file() and path.name in ['gradle.lockfile','verification-metadata.xml',
                'loom-content.json','uv.lock','pyproject.toml','installed.json']:
            result['dependency_locks'][str(path.relative_to(root))]=sha(path)
result['scope']='Current source and artifacts; individual UAT attempts retain their own source/JAR versions.'
(out/'versions.lock.json').write_text(json.dumps(result,indent=2))
print('CLOSURE_WRITTEN',len(result['source_sha256']),len(result['dependency_locks']))
