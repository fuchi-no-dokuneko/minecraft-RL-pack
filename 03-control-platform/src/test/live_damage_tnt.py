from damage_probe import DamageProbe

t=DamageProbe('b','damage-tnt-native');gun=dict(item_id='mc:tnt_cannon',count=1)
try:
    wall=[dict(x=x,y=y,z=-11,block='minecraft:stone') for x in range(2,5) for y in range(64,67)]
    t.call('Reset',dict(scene='gameplay',config=dict(initial_stock=[gun],scene_blocks=wall,
        tnt_break_blocks=False),actors=[dict(key='h',species='human_r',x=3,z=-14.5),
            dict(key='s',species='human_s',x=3,z=-12.5)]))
    h=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'));t.withdraw(h,gun);t.step(65)
    t.step(1,[dict(h,look=dict(yaw=0,pitch=0),operation=dict(action_type='fire_tnt',args={}))])
    t.interact(h,'select_slot',slot=1);t.step(10)
    result,events=t.ledger();assert len(events)>=2,events
    hits=[e for e in events if e['payload']['damage_type']=='explosion.player']
    assert {e['payload']['actor_uuid'] for e in hits}=={a['actor_uuid'] for a in t.world['actors']},events
    for event in hits:
        p=event['payload'];assert p['source_actor_uuid']==h['actor_uuid'] and p['source_life_index']==1
        assert p['weapon_snapshot']['item_id']=='mc:tnt_cannon'
        assert p['attack_tick']<event['tick']
    assert result['total_damage']==sum(e['payload']['damage'] for e in hits)
    print('DAMAGE_TNT_SELF_FRIENDLY_LAUNCH_RECORD_PASS',result['total_damage'])
finally:t.close()
