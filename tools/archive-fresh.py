"""Promote new experiment evidence, excluding installations, worlds and credentials."""
import gzip,json,shutil,subprocess,sys,time
from pathlib import Path
from closure_common import ROOT,digest

fresh=(ROOT/sys.argv[1]).resolve();out=ROOT/'evidence/final'
if not fresh.is_relative_to(ROOT/'fresh-build'):raise ValueError('INVALID_FRESH_DIRECTORY')
completed=fresh/'evidence/closure/fresh-result.json'
assert completed.exists() and json.loads(completed.read_text())['execution_checks_passed'],'FRESH_ROUTES_INCOMPLETE'
def paths(args):
    return set(subprocess.check_output(['git',*args,'--','evidence'],cwd=fresh).decode().split('\0'))-{''}
names=paths(['diff','--name-only','-z','HEAD'])|paths(['ls-files','--others','--exclude-standard','-z'])
started=min(int(p.name.split('-')[0])/1e9 for p in (fresh/'evidence/commands').glob('*-fresh-start-a.json'))
names|={str(p.relative_to(fresh)) for p in (fresh/'evidence').rglob('*')
 if p.is_file() and p.stat().st_mtime>=started}
records=[]
for name in sorted(names):
    p=fresh/name
    if not p.is_file():continue
    if not p.stat().st_size:raise ValueError('EMPTY_FINAL_EVIDENCE:'+name)
    if p.suffix=='.gz':
        with gzip.open(p,'rb') as f:
            while f.read(1024*1024):pass
    target=out/p.relative_to(fresh/'evidence');target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(p,target);records.append({'source':name,'archive':str(target.relative_to(ROOT)),
      'bytes':target.stat().st_size,'sha256':digest(target)})
runtime=out/'runtime';runtime.mkdir(parents=True,exist_ok=True)
for instance in ['a','b','api']:
    for name in ['console.log','server.properties','process.json']:
        p=fresh/'runtime'/instance/name
        if not p.exists():continue
        target=runtime/f'{instance}-{name}.gz'
        with gzip.open(target,'wb') as f:f.write(p.read_bytes())
        records.append({'source':str(p.relative_to(fresh)),'archive':str(target.relative_to(ROOT)),
          'bytes':target.stat().st_size,'sha256':digest(target)})
result={'created_at':time.time(),'source_directory':str(fresh),'files':records,
 'excluded':['dependency caches','installation trees','TLS keys/certificates','runtime world directories']}
with gzip.open(ROOT/'evidence/closure/final-evidence-index.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({'files':len(records),'bytes':sum(r['bytes'] for r in records),'archive':str(out)}))
