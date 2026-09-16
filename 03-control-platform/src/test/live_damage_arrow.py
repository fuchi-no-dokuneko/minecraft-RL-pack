from damage_probe import DamageProbe

t=DamageProbe('b','damage-arrow-native')
stock=[dict(item_id='minecraft:bow',count=1,components={'minecraft:damage':7}),
    dict(item_id='minecraft:arrow',count=8),dict(item_id='minecraft:diamond_sword',count=1)]
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='h',species='human_r',x=.5,z=-15),
        dict(key='w',species='witch_r',x=.5,z=-2.5)],config=dict(initial_stock=stock)))
    h=t.acquire('human_r');t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    for item in stock:t.withdraw(h,item)
    t.interact(h,'use_item',ticks=25,look=dict(yaw=0,pitch=-2))
    t.interact(h,'stop_use')
    launches=[e for e in t.events() if e['event_type']=='PROJECTILE_LAUNCHED']
    assert len(launches)==1,launches
    t.interact(h,'select_slot',slot=2)
    t.step(15)
    result,events=t.ledger();assert len(events)==1,events
    hit=events[0]['payload'];launch=launches[0]
    assert hit['damage_type']=='arrow' and hit['source_actor_uuid']==h['actor_uuid']
    assert hit['weapon_snapshot']==launch['payload']['weapon_snapshot']
    assert hit['weapon_snapshot']['item_id']=='minecraft:bow'
    assert hit['attack_tick']==launch['tick']<events[0]['tick']
    assert t.actor('human_r')['player_screen']['selected_slot']==2
    print('DAMAGE_ARROW_LAUNCH_WEAPON_SURVIVES_SWITCH_PASS',result['total_damage'])
finally:t.close()
