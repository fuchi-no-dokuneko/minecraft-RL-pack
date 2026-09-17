import json,math
from pathlib import Path
from gameplay_probe import GameplayProbe,cell

t=GameplayProbe('b','command-blocked-trace');samples=[];result={}
path=Path('fan-out/command-blocked-result.json')
try:
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(initial_potions=1,
        command_duration_ticks=80,pickup_species=[],scene_blocks=cell(2,-12)),actors=[
        dict(key='caster',species='witch_r',x=.5,z=-15.5),
        dict(key='trapped',species='zombie_r',x=2.5,z=-11.5)]))
    f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    t.cast(f,'COMMAND',(0,-.6,.8))
    for _ in range(40):
        t.step(1);a=t.actor('zombie_r')
        samples.append(dict(tick=t.world['tick'],position=a['position'],skills=a['skills']))
        if a['skills']['path_status']=='PATH_BLOCKED':break
    hits=[e for e in t.events() if e['event_type']=='POTION_HIT'];assert len(hits)==1
    hit=hits[0];a=t.actor('zombie_r')
    assert math.dist([2.5,64,-11.5],hit['payload']['position'])<=4
    assert a['skills']['command_target']==hit['payload']['position']
    assert samples[-1]['skills']['path_status']=='PATH_BLOCKED',samples[-1]
    assert all(2.3<=s['position'][0]<=2.7 and -11.7<=s['position'][2]<=-11.3 for s in samples)
    until=a['skills']['command_until'];t.advance(until-1)
    assert t.actor('zombie_r')['skills']['command_target']==hit['payload']['position']
    t.step(1);a=t.actor('zombie_r');assert not a['skills'].get('command_target')
    events=[e for e in t.events() if e['event_type']=='COMMAND_EXPIRED' and e['payload']['actor_uuid']==a['actor_uuid']]
    assert len(events)==1 and events[0]['tick']==until
    result=dict(status='PASS',episode_id=t.world['episode_id'],hit=hit,samples=samples,expired=events[0],actor=a)
    print('NATIVE_ENCLOSED_COMMAND_PATH_BLOCKED_AND_EXPIRY_PASS',flush=True)
except Exception as error:result=dict(status='FAIL',error=repr(error),samples=samples);raise
finally:
    path.write_text(json.dumps(result,indent=2));t.close()
