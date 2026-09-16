import json
import math
from pathlib import Path
from gameplay_probe import GameplayProbe,cell

t=GameplayProbe('b','night-attributes-native');summary=[]
species=['skeleton_r','zombie_r','witch_r','creeper_r'];xs=[-12,-4,4,12]
try:
    actors=[dict(key=s,species=s,x=x+.5,z=-12.5) for s,x in zip(species,xs)]
    actors.append(dict(key='h',species='human_r',x=6.5,z=-12.5))
    blocks=[b for x in xs if x!=4 for b in cell(x,-13)]
    t.call('Reset',dict(scene='gameplay',actors=actors,config=dict(day_minutes=1,
        night_minutes=[40],scene_blocks=blocks,pickup_species=[])))
    t.acquire();human=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.step(61);t.step(1,[dict(human,operation=dict(action_type='attack',
        args=dict(target_actor_uuid=t.actor()['actor_uuid'])))])
    baseline=t.identities();assert t.actor()['health']<t.actor()['max_health']
    for tick in range(100,1201,50):
        t.advance(tick)
        assert all(not a['burning'] and a['health']==baseline[a['actor_uuid']]['health'] for a in t.world['actors'])
    for target,stage in [(19199,0),(19200,1),(37200,2),(49200,0)]:
        t.advance(target);assert t.world['day_cycle']['night_stage']==stage
        for actor in t.world['actors']:
            if actor['species']=='human_r':continue
            base=baseline[actor['actor_uuid']]
            assert actor['life_state']=='ALIVE'
            assert actor['max_health']==base['max_health']+5*stage
            assert math.isclose(actor['health']/actor['max_health'],base['health']/base['max_health'],abs_tol=1e-6)
            assert actor['attributes']['armor']['value']==base['attributes']['armor']['value']+stage
            assert actor['attributes']['night_damage_add']==stage
        summary.append(dict(tick=target,day_cycle=t.world['day_cycle'],actors=t.world['actors']))
    stages=[e for e in t.events() if e['event_type']=='NIGHT_STAGE']
    assert [(e['tick'],e['payload']['stage']) for e in stages]==[(19200,1),(37200,2),(49200,0)]
    Path('fan-out/night-attributes-result.json').write_text(json.dumps(summary,indent=2))
    print('NIGHT_STAGE_DAWN_ATTRIBUTES_AND_SUNLIGHT_PASS')
finally:t.close()
