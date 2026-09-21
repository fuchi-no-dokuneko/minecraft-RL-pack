import math,json
from pathlib import Path
from live_session import LiveWorld

POSE=dict(x=-2,y=71,z=-15.5,yaw=0,pitch=62,fov=52,width=1920,height=1080)


def native_template():
    data=json.loads(Path('fan-out/native-revive-parity-result.json').read_text())
    assert data['status']=='PASS'
    frames=[next(e['payload']['frame'] for e in case['events'] if e['event_type']=='ACTOR_ACTION')
        for case in data['cases']]
    templates=[{k:v for k,v in frame.items() if k not in ('actor_uuid','actor_session_id')} for frame in frames]
    assert templates[0]==templates[1]
    return templates[0]


def options(blocked):
    actors=[dict(key='caster',species='witch_r',x=-4.5,z=-14,yaw=270,pitch=math.degrees(math.asin(.6))),
        dict(key='dead',species='witch_r',x=.5,z=-12.5,dead=True)]
    if blocked:actors.append(dict(key='blocker',species='human_r',x=.5,z=-12.5))
    actors.append(dict(key='enemy',species='human_r',x=.5,z=-14))
    return dict(actors=actors,config=dict(pickup_species=[],initial_potions=1,command_radius=1))


def prepare(blocked,label):
    t=LiveWorld('b',label)
    try:
        t.call('Reset',dict(scene='gameplay',seed=11,**options(blocked),
            task_definition=dict(stop_spec=dict(castle_success=False,tick_limit=2000))))
        if blocked:t.acquire('human_r')
        t.call('SetCamera',dict(camera_id='uat',mode='fixed',pose=POSE))
        return t.world.copy()
    finally:t.close()


def summarize(before,world,events,blocked):
    target=world['actors'][1];prior=before['actors'][1]
    throws=[e for e in events if e['event_type']=='POTION_THROW']
    hits=[e for e in events if e['event_type']=='POTION_HIT']
    attempts=[e for e in events if e['event_type']=='SPAWN_ATTEMPT' and e['payload']['source']=='REVIVE']
    revived=[e for e in events if e['event_type']=='REVIVED']
    assert len(throws)==len(hits)==len(attempts)==1 and len(revived)==int(not blocked)
    assert throws[0]['payload']['request_id']==hits[0]['payload']['request_id']
    code='BLOCKED_POSITION' if blocked else 'OK'
    assert attempts[0]['payload']['code']==code
    assert target['life_state']==('DEAD' if blocked else 'ALIVE')
    assert target['life_index']==(1 if blocked else 2)
    assert (target['entity_uuid']==prior['entity_uuid'])==blocked
    assert world['tick']==21 and world['actors'][0]['skills']['potions']['REVIVE']==0
    return dict(blocked=blocked,tick=21,code=code,life_index=target['life_index'],health=target['health'],
        actor_uuid=target['actor_uuid'],throw_tick=throws[0]['tick'],hit_tick=hits[0]['tick'],
        revive_ticks=[e['tick'] for e in revived],hit_position=hits[0]['payload']['position'])
