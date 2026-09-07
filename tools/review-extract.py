"""Extract review sources without running upstream installers or binaries."""
from pathlib import Path
import tarfile
import json

pairs=[('mod','worldedit'),('client-observer','craftground')]
for app,name in pairs:
    root=Path(app)/'.local-tool-app/review'
    target=root/name;target.mkdir(exist_ok=True)
    excluded=[];files=0
    with tarfile.open(root/(name+'.tar.gz')) as tar:
        for member in tar.getmembers():
            p=Path(*Path(member.name).parts[1:])
            if not member.isfile() or '..' in p.parts or p.is_absolute():continue
            if p.suffix.lower() in ('.jar','.so','.dll','.dylib','.exe','.zip'):
                excluded.append(str(p));continue
            out=target/p;out.parent.mkdir(parents=True,exist_ok=True)
            out.write_bytes(tar.extractfile(member).read());files+=1
    evidence=Path('evidence/review');evidence.mkdir(exist_ok=True)
    (evidence/(name+'-extraction.json')).write_text(json.dumps({
      'source_only':True,'files':files,'excluded_binaries':excluded,
      'upstream_code_executed':False,'review_status':'pending'},indent=2))
    print(name,files,excluded)
