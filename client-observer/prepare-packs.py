"""Package original assets deterministically into the observer resource directory."""
from pathlib import Path
import hashlib,json,zipfile
from lab.paths import ROOT

out=ROOT/'client-observer/.local-tool-app/runtime/resourcepacks'
out.mkdir(parents=True,exist_ok=True);records={}
for name in ['baseline','training']:
    source=ROOT/'assets/resourcepacks'/name;target=out/(name+'.zip')
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob('*')):
            if path.is_file():
                info=zipfile.ZipInfo(path.relative_to(source).as_posix(),(2026,1,1,0,0,0))
                info.compress_type=zipfile.ZIP_DEFLATED
                archive.writestr(info,path.read_bytes())
    records[name]={'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'bytes':target.stat().st_size}
dest=ROOT/'evidence/assets';dest.mkdir(exist_ok=True)
(dest/'resourcepacks.json').write_text(json.dumps(records,indent=2));print(json.dumps(records))
