"""Record interrupted or damaged evidence without replacing original files."""
import gzip,json,time,subprocess
from pathlib import Path

problems=[];checked=0
for path in Path('evidence').rglob('*'):
    if not path.is_file() or path.suffix not in ['.json','.gz']:continue
    checked+=1
    try:
        if path.stat().st_size==0:raise ValueError('EMPTY_FILE')
        if path.suffix=='.gz':
            with gzip.open(path,'rb') as f:
                while f.read(1024*1024):pass
        else:json.loads(path.read_text())
    except Exception as e:problems.append({'file':str(path),'bytes':path.stat().st_size,'error':str(e)})
files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z']).decode().split('\0')
source_empty=[p for p in files if p and Path(p).suffix in ['.py','.java','.js','.mjs','.sh','.yaml'] and Path(p).is_file() and Path(p).stat().st_size==0]
result={'checked':checked,'problems':problems,'empty_source_files':source_empty,
 'boot':subprocess.check_output(['uptime','-s'],text=True).strip(),
 'kernel':subprocess.check_output(['uname','-r'],text=True).strip(),'observed_epoch':time.time()}
root=Path('evidence/recovery');root.mkdir(exist_ok=True)
with gzip.open(root/f'audit-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps(result,indent=2))
