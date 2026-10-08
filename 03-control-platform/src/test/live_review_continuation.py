"""Compare future autonomous behavior, not just the first restored snapshot."""
import json,sys
from pathlib import Path
from mc_platform.instances import InstanceManager
from continuation_probe import ContinuationProbe,state,same

label=sys.argv[1];folder=Path('fan-out')/('continuation-'+label);folder.mkdir(exist_ok=True)
split=int(sys.argv[2]) if len(sys.argv)>2 else 40
assert 0<split<100 and split%5==0
cut=split//5
species=sys.argv[3] if len(sys.argv)>3 else 'witch_r'
assert species in {'witch_r','zombie_r','skeleton_r','creeper_r'}
t=None;result={}
try:
    t=ContinuationProbe('a','continuation-reference-'+label,species);t.prepare()
    reference=t.sample(20);events=t.decisions()
    result.update(reference=reference,reference_events=events)
    if species=='witch_r':assert any(e['type']=='POTION_HIT' for e in events),'No autonomous skill exercised'
    else:assert any(e['type'] in {'DAMAGE','CREEPER_EXPLODE'} for e in events),'No autonomous combat exercised'
    t.prepare();prefix=t.sample(cut);result['prefix']=prefix
    assert same(reference[:cut],prefix),'Baseline replay differs before checkpoint'
    result['before_restart']=state(t.world)
    episode=t.world['episode_id'];incarnation=t.world['incarnation']
    t.close();t=None
    manager=InstanceManager(Path.cwd());manager.stop('a');manager.start('a',25585,'full')
    t=ContinuationProbe('a','continuation-restored-'+label,species)
    assert t.world['load_kind']=='CLEAN_RELOAD' and t.world['episode_id']==episode
    assert t.world['incarnation']==incarnation+1 and t.world['tick']==split
    result['after_restart']=state(t.world)
    assert same(result['before_restart'],result['after_restart']),'Restored state differs'
    t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    resumed=t.sample(20-cut);result['resumed']=resumed;result['resumed_events']=t.decisions()
    differences=[i for i,(a,b) in enumerate(zip(reference[cut:],resumed)) if not same(a,b)]
    result['different_ticks']=[reference[cut+i]['tick'] for i in differences]
    assert not differences,dict(different_ticks=result['different_ticks'])
    assert same(events,result['resumed_events']),'Future decision events differ'
    result['status']='PASS';print('AUTONOMOUS_CHECKPOINT_CONTINUATION_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:
    (folder/'result.json').write_text(json.dumps(result,indent=2))
    if t:t.close()
