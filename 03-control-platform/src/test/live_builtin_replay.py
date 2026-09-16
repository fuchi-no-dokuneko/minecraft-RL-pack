import json,math
from pathlib import Path
from gameplay_probe import GameplayProbe


def equal(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if isinstance(a,float):return math.isclose(a,b,rel_tol=0,abs_tol=1e-6)
    return a==b


runs=[]
for index in range(3):
    t=GameplayProbe('b',f'builtin-replay-{index}')
    try:
        t.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key='witch',species='witch_r',x=-8.5,z=-12.5),
            dict(key='human',species='human_r',x=.5,z=-12.5)],
            config=dict(day_minutes=600,pickup_species=[])))
        entity=t.actor()['entity_id'];mode='FROZEN' if index==1 else 'SPRINT'
        t.acquire('human_r');t.call('SetConfig',dict(mode=mode))
        states=[]
        for _ in range(20):
            t.step(5)
            states.append([dict(actor=a['actor_uuid'],kind=a['species'],position=a['position'],
                velocity=a['velocity'],health=a['health'],potions=a['skills']['potions']) for a in t.world['actors']])
        events=[dict(tick=e['tick'],kind=e['event_type'],potion=e['payload'].get('potion_kind'),
            position=e['payload'].get('position')) for e in t.events() if e['event_type'] in
            ('POTION_THROW','POTION_HIT','BUILTIN_POTION_DECISION','SPAWN')]
        assert any(e['kind']=='POTION_HIT' and e['potion']=='SUMMON' for e in events),events
        runs.append(dict(entity_id=entity,mode=mode,states=states,events=events))
        # Public clone changes the next allocation parity, then Reset removes it.
        t.call('CloneHuman',dict(source_actor_uuid=t.actor('human_r')['actor_uuid'],position=dict(x=12,y=64,z=-14)))
    finally:t.close()
Path('fan-out/builtin-replay-comparison.json').write_text(json.dumps(runs,indent=2))
assert len({r['entity_id']%2 for r in runs})==2
assert all(equal(runs[0]['states'],r['states']) and equal(runs[0]['events'],r['events']) for r in runs[1:])
print('NATIVE_BUILTIN_RESET_REPLAY_ACROSS_ENTITY_PARITY_PASS',[r['entity_id'] for r in runs])
