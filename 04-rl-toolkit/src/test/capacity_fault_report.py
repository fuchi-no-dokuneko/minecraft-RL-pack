import json,sys
from pathlib import Path
import numpy as np


root=Path(sys.argv[1]);capacity=json.loads((root/'result.json').read_text())
events=json.loads((root/'fault-events.json').read_text())
config=json.loads((root/'configuration.json').read_text())
steps=[json.loads(line) for line in (root/'b.jsonl').read_text().splitlines()]
steps=[r for r in steps if r['kind']=='step' and r['phase']=='measure']
names=['A_PAUSED','A_RESET','A_CRASHED','A_RESTARTING','A_ACTIVE'];phases=[]
assert events[-1]['phase']=='DONE' and not any(e['phase']=='FAILED' for e in events)
starts={name:next(e['at'] for e in events if e['phase']==name) for name in names}
for index,name in enumerate(names):
    start=starts[name];end=starts[names[index+1]] if index+1<len(names) else 2100
    rows=[r for r in steps if start<=r['at']<end]
    rate=len(rows)/(end-start);p95=float(np.percentile([r['duration_ms'] for r in rows],95)) if rows else None
    passed=rate>=config['minimum_transitions_per_second'] and p95 is not None and p95<=config['maximum_step_p95_ms']
    phases.append(dict(phase=name,start=start,end=end,valid_transitions=len(rows),
        transitions_per_second=rate,step_p95_ms=p95,status='PASS' if passed else 'FAIL'))
out=dict(status='PASS' if capacity['engineering_thresholds']=='PASS' and all(p['status']=='PASS' for p in phases) else 'FAIL',
    workload=config['observation']+' job B during native world A pause/reset/crash/restart/active phases',
    warmup_seconds=config['warmup_seconds'],measurement_seconds=config['measurement_seconds'],
    phases=phases,capacity_result=str(root/'result.json'),fault_events=str(root/'fault-events.json'),
    scope='Local two JVMs; no LAN claim',observation=config['observation'],model=config.get('model','none'),
    replay=config.get('replay','none'))
(root/'fault-result.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
