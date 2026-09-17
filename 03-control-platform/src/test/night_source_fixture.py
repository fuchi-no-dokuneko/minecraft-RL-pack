def hit(t,kind,source,target):
    return [e for e in t.events() if e['event_type']=='DAMAGE' and
        e['payload']['damage_type']==kind and e['payload']['source_actor_uuid']==source and
        e['payload']['actor_uuid']==target]


def run(t,bonus,health=0,armor=0):
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(day_minutes=1/1200,
        night_minutes=[40],night_bonus=[health,bonus,armor],pickup_species=[],drop_probability=0,
        initial_potions=2,potion_cap=2,hunger_enabled=False,summon_z=1,
        enabled_species=['witch_r','skeleton_r','creeper_r'],
        summon_weights=dict(skeleton_r=1000000,zombie_r=1,creeper_r=1),
        species_attributes=dict(witch_r=dict(max_health=100))),actors=[
        dict(key='caster',species='witch_r',x=.5,z=-15.5),
        dict(key='target',species='human_r',x=.5,z=-9.5),
        dict(key='creeper',species='creeper_r',x=3.5,z=-15.5,dead=True)]))
    witch=t.acquire();human=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.advance(18001);assert t.world['day_cycle']['night_stage']==1
    # Filter candidates to skeletons for a native bow-bearing night spawn.
    t.call('SetConfig',dict(enabled_species=['witch_r','skeleton_r']))
    t.cast(witch,'SUMMON',(0,-.6,.8),10);skeleton=t.actor('skeleton_r')
    arrow=[]
    for _ in range(80):
        t.step(5);arrow=hit(t,'arrow',skeleton['actor_uuid'],human['actor_uuid'])
        if arrow:break
    assert arrow,'Native skeleton never hit the human'
    t.call('SetConfig',dict(enabled_species=['witch_r','skeleton_r','creeper_r']))
    t.cast(witch,'REVIVE',(.8,-.6,0),8);creeper=t.actor('creeper_r')
    assert creeper['life_state']=='ALIVE' and creeper['life_index']==2
    t.cast(witch,'COMMAND',(0,-1,0),10)
    blast=[]
    for _ in range(60):
        blast=[e for e in t.events() if e['event_type']=='DAMAGE' and
            'explosion' in e['payload']['damage_type'].lower() and
            e['payload']['source_actor_uuid']==creeper['actor_uuid'] and
            e['payload']['actor_uuid']==witch['actor_uuid']]
        if blast:break
        t.step(5)
    assert blast,'Native creeper never damaged the witch'
    assert arrow[0]['payload']['health_after']>0 and blast[0]['payload']['health_after']>0
    result=dict(bonus=bonus,health_bonus=health,armor_bonus=armor,episode_id=t.world['episode_id'],arrow=arrow[0],blast=blast[0],
        spawned=skeleton,revived=creeper,actors=t.world['actors'])
    t.release_actors();return result
