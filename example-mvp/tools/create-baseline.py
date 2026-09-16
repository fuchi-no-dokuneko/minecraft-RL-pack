import gzip,hashlib,json,time
from pathlib import Path
import grpc
from lab.manager import stop,start
from lab.reset import baseline
from lab.rpc import Client

root=Path('assets/world-baseline')
if root.exists():raise FileExistsError('Baseline is immutable; choose a new asset name')
begin=time.perf_counter();stop('b');start('b')
c=Client('b');grpc.channel_ready_future(c.channel).result(timeout=120)
scene=c.call('InitScenario',data={'seed':712367});assert scene['ok'],scene
saved=c.call('Save');assert saved['ok'],saved
c.close();result=baseline('b')
files=[{'path':str(p.relative_to(root)),'bytes':p.stat().st_size,
 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(root.rglob('*')) if p.is_file()]
with gzip.open('assets/world-baseline.manifest.json.gz','wt') as f:json.dump(files,f)
result.update(seconds=time.perf_counter()-begin,files=len(files),bytes=sum(p['bytes'] for p in files),
 mod_sha256=hashlib.sha256(Path('runtime/b/mods/minecraft-rl.jar').read_bytes()).hexdigest(),scene=scene)
with gzip.open('evidence/persistence/baseline-creation.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({k:v for k,v in result.items() if k!='scene'}),flush=True)
print(json.dumps(start('b',refresh_mod=False)))
