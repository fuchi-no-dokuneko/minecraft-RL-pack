"""Read-only progress for native capacity runs; final report owns acceptance."""
import json,sys,time
from pathlib import Path

root=Path(sys.argv[1]);positions={};counts={}
def read(path):
    try:return json.loads(path.read_text())
    except (OSError,ValueError):return None

while True:
    result=read(root/'result.json')
    if result:
        print(json.dumps(dict(final=result['engineering_thresholds'],qualification=result['qualification'],
            worlds=[{k:w.get(k) for k in ('world_uuid','transitions_per_second','step_p95_ms','error')} for w in result['worlds']])),flush=True)
        break
    config=read(root/'configuration.json') or {};warm=config.get('warmup_seconds',300)
    for path in root.glob('?.jsonl'):
        count=counts.setdefault(path.stem,dict(warmup=0,measure=0,errors=0))
        with path.open() as stream:
            stream.seek(positions.get(path.name,0))
            while True:
                line=stream.readline()
                if not line or not line.endswith('\n'):break
                row=json.loads(line);positions[path.name]=stream.tell()
                if row['kind']=='step':count[row['phase']]+=1
                if row['kind'] in ('error','cleanup_error'):count['errors']+=1
    meter=root/'resources.jsonl';elapsed=0;ram=None
    if meter.exists() and meter.stat().st_size:
        with meter.open('rb') as stream:
            stream.seek(max(0,meter.stat().st_size-16384))
            for line in reversed(stream.read().splitlines()):
                try:
                    row=json.loads(line);elapsed=row['at'];ram=round(100*row['ram_used']/row['ram_total'],1);break
                except ValueError:pass
    rates={name:round(c['measure']/max(1,elapsed-warm),2) for name,c in counts.items()}
    print(json.dumps(dict(elapsed=round(elapsed),phase='measure' if elapsed>=warm else 'warmup',
        counts=counts,provisional_rates=rates,ram_percent=ram)),flush=True)
    time.sleep(50)
