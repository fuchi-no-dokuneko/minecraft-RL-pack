from live_session import LiveWorld

t=LiveWorld('b','revive-blocked-native')
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='caster',species='witch_r',x=-4.5,z=-14),
        dict(key='dead',species='witch_r',x=.5,z=-12.5,dead=True),
        dict(key='blocker',species='human_r',x=.5,z=-12.5)],config=dict(pickup_species=[])))
    target=t.world['actors'][1]
    caster=t.acquire();t.acquire('human_r')
    t.call('SetConfig',dict(mode='SPRINT'))
    t.step(20,[dict(caster,operation=dict(action_type='cast_potion',args=dict(
        potion_kind='REVIVE',launch_direction=dict(x=.8,y=-.6,z=0))))])
    current=next(a for a in t.world['actors'] if a['actor_uuid']==target['actor_uuid'])
    assert current['life_state']=='DEAD' and current['life_index']==1
    assert current['entity_uuid']==target['entity_uuid']
    assert t.world['deaths'][0]['status']=='DEAD'
    events=t.call('GetEvents')['events']
    assert any(e['event_type']=='SPAWN_ATTEMPT' and e['payload']['source']=='REVIVE' and
               e['payload']['code']=='BLOCKED_POSITION' for e in events)
    print('NATIVE_REVIVE_OCCUPIED_POSITION_REJECTION_PASS')
finally:t.close()
