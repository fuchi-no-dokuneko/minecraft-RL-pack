def setup(t,ranged=False):
    weapon=dict(item_id='minecraft:bow' if ranged else 'minecraft:iron_sword',count=1,
        components={'minecraft:damage':7,'minecraft:enchantments':{'levels':
            {'minecraft:flame' if ranged else 'minecraft:fire_aspect':1}}})
    stock=[weapon,dict(item_id='minecraft:arrow',count=8),dict(item_id='minecraft:diamond_sword',count=1)]
    t.release_actors()
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='shooter',species='human_r',x=.5,z=-14.5),
        dict(key='victim',species='witch_r',x=.5,z=-2.5 if ranged else -12.5)],
        config=dict(initial_stock=stock,species_attributes=dict(witch_r=dict(max_health=100)))))
    frame=t.acquire('human_r');target=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    for item in stock:t.withdraw(frame,item)
    t.step(65)
    if ranged:
        t.interact(frame,'use_item',ticks=25,look=dict(yaw=0,pitch=-2));t.interact(frame,'stop_use')
    else:t.step(1,[dict(frame,operation=dict(action_type='attack',args=dict(target_actor_uuid=target['actor_uuid'])))])
    t.interact(frame,'select_slot',slot=2)
    return frame,target,weapon


def check(t,frame,target,weapon):
    result,events=t.ledger()
    direct=[e for e in events if e['payload']['damage_type'] in {'player','arrow'}]
    burns=[e for e in events if e['payload']['damage_type']=='onFire']
    assert direct and burns,(direct,burns)
    for event in burns:
        p=event['payload']
        assert p['source_kind']=='ACTOR' and p['source_actor_uuid']==frame['actor_uuid']
        assert p['actor_uuid']==target['actor_uuid'] and p['source_life_index']==1
        assert p['weapon_snapshot']['item_id']==weapon['item_id']
        assert p['weapon_snapshot']['components']['minecraft:damage']==7
        assert p['attack_tick']<=direct[0]['tick']<event['tick']
    return dict(total=result['total_damage'],direct=direct,burns=burns)
