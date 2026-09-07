import gzip,hashlib,json,time
from pathlib import Path
from lab.trajectory import trial,normalize

from lab.mechanism_script import ENTRIES as entries
root=Path('evidence/trajectories');root.mkdir(exist_ok=True)
baseline=None;reports=[]
for index,mode in enumerate(['PLAY','SPRINT','SPRINT','SPRINT']):
    result=trial('a',mode,entries,ticks=96,mechanisms=True)
    normalized=normalize(result,actors=True)
    path=root/f'mechanisms-{index}-{time.time_ns()}.json.gz'
    with gzip.open(path,'wt') as f:json.dump(result,f)
    if baseline is None:baseline=normalized
    differences=[{'relative_tick':i,'expected':a,'actual':b}
      for i,(a,b) in enumerate(zip(baseline,normalized)) if a!=b]
    if differences:
        with gzip.open(root/f'mechanism-diff-{index}-{time.time_ns()}.json.gz','wt') as f:json.dump(differences,f)
    types={e['type'] for frame in normalized for e in frame['events']}
    required={'shot','hit','death','revival','pregnancy','birth','mature','spawn'}
    report={'mode':mode,'equal':baseline==normalized,'frames':len(normalized),
      'wall_seconds':result['wall_seconds'],'game_tps':96/result['wall_seconds'],
      'events':sorted(types),'missing_events':sorted(required-types),'script_rejected':'script_rejected' in types,
      'sha256':hashlib.sha256(json.dumps(normalized,sort_keys=True).encode()).hexdigest(),'file':str(path)}
    reports.append(report);print(json.dumps(report),flush=True)
(root/f'mechanism-result-{time.time_ns()}.json').write_text(json.dumps(reports,indent=2))
assert all(r['equal'] and not r['missing_events'] and not r['script_rejected'] for r in reports)
