from damage_probe import DamageProbe

t=DamageProbe('b','damage-lives-native')
axe=dict(item_id='minecraft:netherite_axe',count=1)
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='h',species='human_r',x=.5,z=-14.5),
        dict(key='victim',species='witch_r',x=.5,z=-12.5),
        dict(key='caster',species='witch_r',x=-3.5,z=-12.5)],
        config=dict(initial_stock=[axe],species_attributes=dict(witch_r=dict(max_health=5)),pickup_species=[])))
    h=t.acquire('human_r');victim=t.acquire();caster=t.world['actors'][2]
    lease=t.call('AcquireActor',dict(actor_uuid=caster['actor_uuid'],controller_id='uat'))
    w=dict(actor_uuid=caster['actor_uuid'],actor_session_id=lease['actor_session_id']);t.leases.append(w)
    t.call('SetConfig',dict(mode='SPRINT'));t.withdraw(h,axe);t.step(65)
    entity=t.actor()['entity_uuid']
    attack=dict(h,operation=dict(action_type='attack',args=dict(target_actor_uuid=victim['actor_uuid'])))
    t.step(1,[attack]);assert t.actor()['life_state']=='DEAD'
    t.cast(w,'REVIVE',(.8,-.6,0),ticks=35)
    assert t.actor()['life_index']==2 and t.actor()['entity_uuid']!=entity
    t.step(1,[attack]);assert t.actor()['life_state']=='DEAD'
    result,events=t.ledger();hits=[e['payload'] for e in events if e['payload']['actor_uuid']==victim['actor_uuid']]
    assert [p['life_index'] for p in hits]==[1,2] and [p['damage'] for p in hits]==[5,5]
    assert all(p['instant_death'] for p in hits) and result['total_damage']==10
    assert all(p['source_actor_uuid']==h['actor_uuid'] for p in hits)
    print('DAMAGE_DEATH_REVIVAL_LIFE_INDEX_PASS')
finally:t.close()
