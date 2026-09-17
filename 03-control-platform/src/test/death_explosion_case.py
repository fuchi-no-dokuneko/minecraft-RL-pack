from uuid import uuid4


def run(t,probability):
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(initial_potions=1,
        drop_probability=probability,drop_count=3,pickup_species=[],day_minutes=600,
        species_attributes=dict(witch_r=dict(max_health=100))),actors=[
        dict(key='witch',species='witch_r',x=.5,z=-12.5),
        dict(key='creeper',species='creeper_r',x=.5,z=-10.5)]))
    f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));key=str(uuid4())
    args=dict(expected_tick=0,n_ticks=1,actions=[dict(f,operation=dict(action_type='cast_potion',
        args=dict(potion_kind='COMMAND',launch_direction=dict(x=0,y=-1,z=0))))])
    replies=[t.call('Step',args,request_id=key) for _ in range(3)]
    assert replies[0]==replies[1]==replies[2]
    while t.actor('creeper_r')['life_state']=='ALIVE':
        assert t.world['tick']<100,'CREEPER_DID_NOT_EXPLODE'
        t.step(1)
    for _ in range(3):t.step(1)
    events=t.events();blasts=[e for e in events if e['event_type']=='CREEPER_EXPLODE']
    deaths=[e for e in events if e['event_type']=='DEATH']
    drops=[e for e in events if e['event_type']=='DROP_DECISION']
    assert len(blasts)==len(deaths)==len(drops)==1,(blasts,deaths,drops)
    d=deaths[0];assert d['payload']['species']=='creeper_r'
    assert d['payload']['actor_uuid']==blasts[0]['payload']['actor_uuid']
    assert d['tick']==blasts[0]['tick'] and d['payload']['life_index']==1
    assert drops[0]['payload']==dict(death_id=d['payload']['death_id'],count=3*probability)
    assert t.world['ground_souls']==3*probability and t.actor()['life_state']=='ALIVE'
    result=dict(episode_id=t.world['episode_id'],probability=probability,request_id=key,
        blast=blasts[0],death=d,drop=drops[0],ground_souls=t.world['ground_souls'])
    t.release_actors();return result
