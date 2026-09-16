import hashlib
import json
from pathlib import Path
import zipfile

p=Path('mod/.local-tool-app/worldedit.jar')
with zipfile.ZipFile(p) as z:
    bad=[n for n in z.namelist() if n.lower().endswith(('.dll','.exe','.so','.dylib','.a','.o'))]
    metadata=json.loads(z.read('fabric.mod.json'))
result={'source':'https://cdn.modrinth.com/data/1u6JkXh5/versions/WTAFvuRx/worldedit-mod-7.3.8.jar',
 'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'native_executables':bad,
 'id':metadata['id'],'version':metadata['version'],'size':p.stat().st_size}
Path('evidence/review/worldedit-artifact.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
if bad:raise SystemExit('Unexpected native executables; do not load')
