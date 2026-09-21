from damage_probe import DamageProbe

t=DamageProbe('b','damage-fire-native')
try:
    blocks=[dict(x=0,y=63,z=-13,block='minecraft:netherrack'),
        dict(x=0,y=64,z=-13,block='minecraft:fire')]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='victim',species='witch_r',x=.5,z=-12.5)],
        config=dict(scene_blocks=blocks,species_attributes=dict(witch_r=dict(max_health=100)))))
    frame=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));t.step(12)
    t.step(20,[dict(frame,move=dict(world_dx=1,world_dz=0))]);t.step(100)
    result,events=t.ledger();assert events and result['total_damage']>0
    kinds={e['payload']['damage_type'] for e in events}
    assert {'inFire','onFire'}<=kinds,kinds
    for event in events:
        p=event['payload']
        assert p['source_kind']=='ENVIRONMENT' and p['weapon_snapshot'] is None
        assert p['source_actor_uuid'] is None and p['attack_tick']<=event['tick']
    print('DAMAGE_FIRE_NATIVE_ENVIRONMENT_PASS',result['total_damage'],sorted(kinds))
finally:t.close()
