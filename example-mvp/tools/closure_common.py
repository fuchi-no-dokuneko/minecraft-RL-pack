import gzip,hashlib,json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence/closure'

def digest(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def save(name,value):
    OUT.mkdir(parents=True,exist_ok=True);p=OUT/name
    if name.endswith('.gz'):
        with gzip.open(p,'wt') as f:json.dump(value,f,sort_keys=True)
    else:p.write_text(json.dumps(value,indent=2)+'\n')
    return {'path':str(p.relative_to(ROOT)),'sha256':digest(p),'bytes':p.stat().st_size}

def manifest(paths):
    return {str(p.relative_to(ROOT)):{'sha256':digest(p),'bytes':p.stat().st_size}
      for p in sorted(set(paths)) if p.is_file()}
