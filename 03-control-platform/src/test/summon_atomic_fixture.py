from uuid import uuid4


def run(t,name,spaces=None,enabled=None):
    config=dict(initial_potions=1,potion_cap=2,summon_z=3,summon_radius=4,
        day_minutes=600,pickup_species=[])
    if enabled is not None:config['enabled_species']=enabled
    if spaces is not None:
        free={(0,-13),*((x,-13) for x in range(1,spaces+1))}
        config['scene_blocks']=[dict(x=x,y=y,z=z,block='minecraft:stone')
            for x in range(-4,5) for z in range(-17,-7) for y in range(64,70) if (x,z) not in free]
    t.call('Reset',dict(scene='gameplay',seed=11,config=config,
        actors=[dict(key='caster',species='witch_r',x=.5,z=-12.5,souls=7)]))
    f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));request=str(uuid4())
    args=dict(expected_tick=0,n_ticks=10,actions=[dict(f,operation=dict(action_type='cast_potion',
        args=dict(potion_kind='SUMMON',launch_direction=dict(x=0,y=-1,z=0))))])
    replies=[t.call('Step',args,request_id=request) for _ in range(3)]
    assert replies[0]==replies[1]==replies[2] and t.world['tick']==10
    a=t.actor();assert a['skills']['potions']['SUMMON']==0 and a['skills']['soul_balance']==7
    events=t.events();hits=[e for e in events if e['event_type']=='POTION_HIT']
    throws=[e for e in events if e['event_type']=='POTION_THROW']
    assert len(hits)==len(throws)==1 and hits[0]['payload']['request_id']==request
    spawn=[e for e in events if e['event_type']=='SPAWN'];hit=hits[0]
    code='NO_CANDIDATE' if enabled==['witch_r'] else 'NO_SPAWN_SPACE' if spaces is not None and spaces<3 else 'OK'
    assert hit['payload']['result']['code']==code,hit
    count=3 if code=='OK' else 0
    assert hit['payload']['result']['count']==len(spawn)==count and len(t.world['actors'])==1+count
    for e in spawn:
        p=e['payload'];assert e['tick']==hit['tick']
        assert p['species'] in (enabled or ['skeleton_r','zombie_r','creeper_r'])
        assert p['parent_actor_uuid']==f['actor_uuid'] and p['seed']==11 and p['source']=='SUMMON'
    native=t.entities();ids={e['payload']['actor_uuid'] for e in spawn}
    assert {e['actor']['actor_uuid'] for e in native if e.get('actor',{}).get('actor_uuid') in ids}==ids
    if spaces==3:assert {tuple(e['payload']['position']) for e in spawn}=={(x+.5,64,-12.5) for x in (1,2,3)}
    result=dict(name=name,episode_id=t.world['episode_id'],request_id=request,hit=hit,
        spawn=spawn,actor=a,actors=t.world['actors'],native=native)
    t.release_actors();return result
