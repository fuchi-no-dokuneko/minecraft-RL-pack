import math
from gameplay_probe import GameplayProbe

t=GameplayProbe('b','command-group-native')
try:
    actors=[dict(key='caster',species='witch_r',x=.5,z=-12.5),
        dict(key='skeleton',species='skeleton_r',x=-1.5,z=-12.5),
        dict(key='zombie',species='zombie_r',x=2.5,z=-12.5),
        dict(key='creeper',species='creeper_r',x=.5,z=-10.5),
        dict(key='outside',species='witch_r',x=12.5,z=-12.5)]
    t.call('Reset',dict(scene='gameplay',actors=actors,config=dict(pickup_species=[],day_minutes=600)))
    frame=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    request=t.cast(frame,'COMMAND',(0,-1,0))['request_id']
    t.step(1,[dict(frame,look=dict(yaw=90,pitch=0))])
    hit=None
    for _ in range(30):
        matches=[e for e in t.events() if e['event_type']=='POTION_HIT']
        if matches:hit=matches[0];break
        t.step(1)
    assert hit and hit['payload']['request_id']==request
    selected=hit['payload']['result'];assert len(selected)==4,selected
    expected={a['actor_uuid'] for a in t.world['actors'] if a['position'][0]<10}
    assert {e['payload']['actor_uuid'] for e in selected}==expected
    for event in selected:
        actor=t.identities()[event['payload']['actor_uuid']]
        assert actor['skills']['command_target']==hit['payload']['position']
        assert actor['skills']['command_source_event_id']==event['event_id']
        assert actor['skills']['command_until']==hit['tick']+200
    outside=next(a for a in t.world['actors'] if a['actor_uuid'] not in expected)
    assert not outside['skills'].get('command_target')
    for _ in range(30):
        blasts=[e for e in t.events() if e['event_type']=='CREEPER_EXPLODE']
        if blasts:break
        t.step(5)
    assert len(blasts)==1,blasts
    blast=blasts[0];creeper=t.identities()[blast['payload']['actor_uuid']]
    assert creeper['life_state']=='DEAD'
    assert math.dist(blast['payload']['position'],hit['payload']['position'])<=1
    events=t.events()
    deaths=[e for e in events if e['event_type']=='DEATH' and e['payload']['actor_uuid']==creeper['actor_uuid']]
    assert len(deaths)==1
    assert any(e['event_type']=='DAMAGE' and e['payload'].get('source_actor_uuid')==creeper['actor_uuid'] for e in events)
    assert any(e['event_type']=='DROP_DECISION' and e['payload']['death_id']==deaths[0]['payload']['death_id'] for e in events)
    print('COMMAND_FOUR_SPECIES_RADIUS_CREEPER_EXPLOSION_PASS')
finally:t.close()
