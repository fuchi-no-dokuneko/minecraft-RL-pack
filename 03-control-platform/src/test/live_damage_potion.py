from damage_probe import DamageProbe

t=DamageProbe('b','damage-potion-native')
potion=dict(item_id='minecraft:splash_potion',count=1,components={
    'minecraft:potion_contents':{'potion':'minecraft:strong_harming'}})
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='h',species='human_r',x=-8.5,z=-12.5),
        dict(key='s',species='human_s',x=-6.5,z=-12.5)],config=dict(initial_stock=[potion])))
    h=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.withdraw(h,potion);t.step(65)
    t.interact(h,'use_item',look=dict(yaw=270,pitch=60));t.step(25)
    result,events=t.ledger();assert events
    hits=[e for e in events if e['payload']['damage_type']=='indirectMagic']
    assert hits,events
    for event in hits:
        p=event['payload'];assert p['source_actor_uuid']==h['actor_uuid']
        assert p['weapon_snapshot']['item_id']=='minecraft:splash_potion'
        assert p['weapon_snapshot']['components']['minecraft:potion_contents']['potion']=='minecraft:strong_harming'
        assert p['attack_tick']<event['tick']
    assert any(e['payload']['actor_uuid']==h['actor_uuid'] for e in hits)
    print('DAMAGE_NATIVE_SPLASH_POTION_AND_SELF_PASS',result['total_damage'])
finally:t.close()
