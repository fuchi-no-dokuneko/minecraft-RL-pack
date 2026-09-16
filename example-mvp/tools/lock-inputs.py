import subprocess
from closure_common import ROOT,manifest,save

source=[]
for name in subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0'):
    if name and name!='versions.lock.json' and not name.startswith(('evidence/','assets/','spec/','dev-log/')):source.append(ROOT/name)
assets=list((ROOT/'assets').rglob('*'))+list((ROOT/'mod/src/main/resources').rglob('*'))
installed=[ROOT/f'mod/.local-tool-app/{n}.jar' for n in ['fabric-server','fabric-api','worldedit']]
installed+=[ROOT/'client-observer/.local-tool-app/native/libcraftground-capture.so']
installed+=list((ROOT/'client-observer/.local-tool-app/runtime/resourcepacks').glob('*.zip'))
for directory in ['mod/.local-tool-app/launcher-cache/libraries','mod/.local-tool-app/launcher-cache/.fabric/server',
 '.local-tool/gradle-cache/caches/fabric-loom/assets']:
    installed+=list((ROOT/directory).rglob('*'))
installed+=[ROOT/f'.local-tool/downloads/{n}' for n in ['jdk.tar.gz','uv.tar.gz','gradle.zip']]
installed+=list((ROOT/'client-browser/.local-tool-app/downloads').glob('*.tgz'))
for label,files in [('sources',source),('assets',assets),('installed-inputs',installed)]:
    print(save(label+'.json.gz',manifest(files)))
