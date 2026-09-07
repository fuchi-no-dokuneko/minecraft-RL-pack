import gzip,json,time,hashlib
from pathlib import Path
from lab.trajectory import trial,normalize

entries=[{'at':at,'kind':'lever','x':-6,'z':z,'powered':powered}
 for at,powered in [(0,True),(12,False),(24,True),(36,False)] for z in range(10,19,2)]
root=Path('evidence/trajectories');root.mkdir(exist_ok=True)
trials=[trial('b','PLAY',entries,ticks=48,reference=True),
        trial('a','PLAY',entries,ticks=48),trial('a','SPRINT',entries,ticks=48)]
baseline=normalize(trials[0]);results=[]
for index,result in enumerate(trials):
    normalized=normalize(result)
    path=root/f'redstone-{index}-{time.time_ns()}.json.gz'
    with gzip.open(path,'wt') as f:json.dump(result,f)
    differences=[]
    for tick,(expected,actual) in enumerate(zip(baseline,normalized)):
        if expected!=actual:differences.append({'relative_tick':tick,'expected':expected,'actual':actual})
    report={'equal':baseline==normalized,'frames':len(normalized),'wall_seconds':result['wall_seconds'],
      'sha256':hashlib.sha256(json.dumps(normalized,sort_keys=True).encode()).hexdigest(),'file':str(path)}
    if differences:
        with gzip.open(root/f'diff-{index}-{time.time_ns()}.json.gz','wt') as f:json.dump(differences,f)
    results.append(report)
(root/f'redstone-result-{time.time_ns()}.json').write_text(json.dumps(results,indent=2));print(json.dumps(results))
assert all(r['equal'] for r in results)
