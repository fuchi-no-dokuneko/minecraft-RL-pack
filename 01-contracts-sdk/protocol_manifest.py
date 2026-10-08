"""Generate the distributable identity of the shared wire and JSON contracts."""
import hashlib,json,sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TARGET=ROOT/'src/main/mc_contracts/protocol.json'


def identity():
    files=list((ROOT/'config/content-config').rglob('*.json'))
    files+=list((ROOT/'src/main/proto').rglob('*.proto'))
    digest=hashlib.sha256()
    for path in sorted(files,key=lambda p:p.relative_to(ROOT).as_posix()):
        digest.update(path.relative_to(ROOT).as_posix().encode()+b'\0')
        digest.update(path.read_bytes()+b'\0')
    return dict(version=1,schema_sha256=digest.hexdigest())


if __name__=='__main__':
    value=identity()
    if '--check' in sys.argv:
        if json.loads(TARGET.read_text())!=value:raise SystemExit('Stale protocol manifest; regenerate SDK')
    else:TARGET.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')
