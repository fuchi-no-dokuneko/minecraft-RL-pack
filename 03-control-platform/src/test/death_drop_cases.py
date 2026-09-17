from uuid import uuid4


def events(t,kind):return [e for e in t.events() if e['event_type']==kind]


def boundaries(t):
    out=[]
    for probability in (0,1):
        actors=[dict(key=kind,species=kind,x=-6+4*i,z=-12.5,dead=True)
            for i,kind in enumerate(('skeleton_r','zombie_r','witch_r','creeper_r'))]
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(
            drop_probability=probability,drop_count=1,pickup_species=[])))
        t.call('SetConfig',dict(mode='SPRINT'))
        ids={d['death_id'] for d in t.world['deaths']};assert len(ids)==4
        assert t.world['ground_souls']==4*probability
        for _ in range(3):t.step(1)
        drops=events(t,'DROP_DECISION');deaths=events(t,'DEATH')
        assert len(drops)==len(deaths)==4
        assert {e['payload']['species'] for e in deaths}=={a['species'] for a in actors}
        assert all(e['payload']['life_index']==1 and e['payload']['death_tick']==0 for e in deaths)
        assert {e['payload']['death_id'] for e in drops}==ids
        assert all(e['payload']['count']==probability for e in drops)
        assert t.world['ground_souls']==4*probability
        out.append(dict(probability=probability,drop_count=1,tick=t.world['tick'],
            episode_id=t.world['episode_id'],ground_souls=t.world['ground_souls'],decisions=drops,deaths=deaths))
    return out


def second_life(t):
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='target',species='skeleton_r',x=.5,z=-12.5,dead=True),
        dict(key='killer',species='human_r',x=.5,z=-14.5)],config=dict(
            day_minutes=.05,night_minutes=[.1],revive_cd_ticks=20,drop_probability=1,drop_count=1,
            pickup_species=[],species_attributes=dict(skeleton_r=dict(max_health=1,armor=0)))))
    t.call('SetConfig',dict(mode='SPRINT'));frame=t.acquire('human_r')
    original=t.actor('skeleton_r');first=t.world['deaths'][0]
    t.step(60,[dict(frame)]);revived=t.actor('skeleton_r')
    assert revived['life_state']=='ALIVE' and revived['life_index']==2 and revived['health']==1
    assert revived['entity_uuid']!=original['entity_uuid']
    args=dict(expected_tick=60,n_ticks=1,actions=[dict(frame,operation=dict(
        action_type='attack',args=dict(target_actor_uuid=revived['actor_uuid'])))])
    request=str(uuid4());results=[t.call('Step',args,request_id=request) for _ in range(3)]
    assert results[0]==results[1]==results[2]
    t.call('Observe');assert t.world['tick']==61 and t.actor('skeleton_r')['life_state']=='DEAD'
    for _ in range(3):t.step(1,[dict(frame)])
    deaths=events(t,'DEATH');drops=events(t,'DROP_DECISION')
    assert len(deaths)==len(drops)==2 and t.world['ground_souls']==2
    assert {e['payload']['life_index'] for e in deaths}=={1,2}
    assert len({e['payload']['death_id'] for e in deaths})==2
    return dict(first=first,revived=revived,request_id=request,retries=3,tick=t.world['tick'],deaths=deaths,decisions=drops)
