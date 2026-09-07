"""Compare normal vanilla world ticks against the controlled PLAY/SPRINT traces."""
import gzip,json,time,hashlib,os
from pathlib import Path
from lab.trajectory import trial,normalize

root=Path('evidence/trajectories');root.mkdir(exist_ok=True)
reference=json.load(gzip.open('evidence/gametest/reference.json.gz','rt'))
assert not reference['hub_active'] and not reference['tick_controller']
entries=[{'at':at,'kind':'lever','x':-6,'z':z,'powered':on}
 for at,on in [(0,True),(12,False),(24,True),(36,False)] for z in range(10,19,2)]
def clean(result):
    frames=normalize(result)
    orders=sorted({t['order'] for f in frames for t in f['updates']['pending_block_ticks']})
    rank={value:i for i,value in enumerate(orders)}
    for frame in frames:
        for tick in frame['updates']['pending_block_ticks']:tick['order']=rank[tick['order']]
        for block in frame['circuits']:
            for field in ['block_light','sky_light','surface_y','biome']:block.pop(field,None)
    return frames
baseline=clean(reference);assert len(baseline)==49
results=[]
for repeat in range(3):
    for mode in ['PLAY','SPRINT']:
        run=trial(os.environ.get('RL_TEST_INSTANCE','b'),mode,entries,ticks=48,reference=True);actual=clean(run)
        path=root/f'independent-{mode}-{repeat}-{time.time_ns()}.json.gz'
        differences=[{'tick':i,'expected':e,'actual':a} for i,(e,a) in enumerate(zip(baseline,actual)) if e!=a]
        with gzip.open(path,'wt') as f:json.dump({'run':run,'differences':differences},f)
        result={'mode':mode,'repeat':repeat,'equal':baseline==actual,'frames':len(actual),
          'difference_count':len(differences),'evidence':str(path),
          'sha256':hashlib.sha256(json.dumps(actual,sort_keys=True).encode()).hexdigest()}
        results.append(result);print(json.dumps(result),flush=True)
with gzip.open(root/f'independent-result-{time.time_ns()}.json.gz','wt') as f:json.dump(results,f)
assert all(r['equal'] for r in results)
