"""Verify Loom output entry bytes independently of regenerated ZIP timestamps."""
import gzip,hashlib,json,sys,zipfile
from pathlib import Path

root=Path(__file__).resolve().parents[1]
cache=root/'mod/.gradle/loom-cache/remapped_mods'
manifest=root/'mod/gradle/loom-content-lock.json.gz'
def content(path):
    with zipfile.ZipFile(path) as z:
        value={i.filename:hashlib.sha256(z.read(i)).hexdigest()
          for i in z.infolist() if not i.is_dir()}
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
if '--write' in sys.argv:
    expected={str(p.relative_to(cache)):content(p) for p in cache.rglob('*.jar')
      if not p.name.endswith('-sources.jar')}
    with gzip.open(manifest,'wt') as f:json.dump(expected,f,sort_keys=True)
else:
    expected=json.load(gzip.open(manifest,'rt'))
    actual={str(p.relative_to(cache)):p for p in cache.rglob('*.jar') if not p.name.endswith('-sources.jar')}
    if actual.keys()!=expected.keys():raise SystemExit('LOOM_ARTIFACT_SET_MISMATCH')
    for name,path in actual.items():
        if content(path)!=expected[name]:raise SystemExit('LOOM_CONTENT_MISMATCH:'+name)
print(json.dumps({'verified_remapped_jars':len(expected),'zip_timestamps_excluded':True}))
