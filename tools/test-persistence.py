"""Restart one actual Fabric instance and compare persistent state."""
import gzip,json,time,hashlib
from pathlib import Path
from lab.rpc import Client
from lab.process_state import stop
from lab.manager import start

records=[];c=Client();jar=Path('runtime/a/mods/minecraft-rl.jar')
artifact_before=hashlib.sha256(jar.read_bytes()).hexdigest()
def call(method,**args):
    result=c.call(method,**args);records.append({'method':method,'args':args,'result':result})
    assert result['ok'],result
    return result

scene=call('InitScenario',data={'seed':712367})
call('Fixture',data={'op':'materials'})
call('Fixture',data={'op':'identified_gear','equipment_id':'persistent-gun'})
call('Fixture',data={'op':'turret','ammo':9})
call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'})
lease=call('AcquireControl',actor_id='human',controller='RL')['data']['lease']
for sequence,action in enumerate([{'kind':'equip'},
 {'kind':'ability','ability':'breed','target_id':'monster'},
 {'kind':'shoot','target_id':'advanced'}],1):
    state=call('Observe')
    call('SubmitAction',episode_id=scene['data']['episode_id'],expected_tick=state['tick'],
      action={'actor_id':'human','lease':lease,'sequence':sequence,**action})
    call('Step',ticks=1,expected_tick=state['tick'])
call('Save');before=call('Observe')
box={'min':[-8,-61,-8],'max':[23,-54,23],'page_size':8192}
region_before=call('GetRegionSnapshot',data=box)
records.append({'process_stop':stop('a')});c.close()
records.append({'process_start':start('a',refresh_mod=False)});deadline=time.monotonic()+120
while True:
    c=Client()
    try:
        after=c.call('Observe')
        if len(after.get('data',{}).get('actors',[]))==len(before['data']['actors']):break
    except Exception:pass
    c.close()
    if time.monotonic()>deadline:raise TimeoutError('RESTART_NOT_READY')
    time.sleep(.5)
region_after=call('GetRegionSnapshot',data=box)
result={'tick_equal':before['tick']==after['tick'],'actors_equal':before['data']['actors']==after['data']['actors'],
 'artifact_equal':artifact_before==hashlib.sha256(jar.read_bytes()).hexdigest(),
 'events_equal':before['data']['events']==after['data']['events'],
 'region_hash_equal':region_before['data']['snapshot_sha256']==region_after['data']['snapshot_sha256'],
 'before':before,'after':after,'records':records}
root=Path('evidence/persistence');root.mkdir(exist_ok=True)
with gzip.open(root/f'restart-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({k:v for k,v in result.items() if k.endswith('_equal')}));c.close()
assert all(v for k,v in result.items() if k.endswith('_equal'))
