from damage_probe import DamageProbe

t=DamageProbe('b','damage-melee-native')
sword=dict(item_id='minecraft:netherite_axe',count=1,components={'minecraft:damage':4})
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='h',species='human_r',x=.5,z=-12.5),
        dict(key='w',species='witch_r',x=.5,z=-10.5)],config=dict(initial_stock=[sword],
        species_attributes=dict(witch_r=dict(max_health=5)),pickup_species=[])))
    h=t.acquire('human_r');w=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    t.withdraw(h,sword);t.step(65)
    assert t.actor('human_r')['attack_damage']==10
    before=t.world['snapshot_id']
    t.step(1,[dict(h,operation=dict(action_type='attack',args=dict(target_actor_uuid=w['actor_uuid'])))])
    result,events=t.ledger(region_id='score')
    assert len(events)==1 and result['total_damage']==5
    hit=events[0]['payload']
    assert hit['instant_death'] and hit['life_index']==1
    assert hit['source_actor_uuid']==h['actor_uuid'] and hit['source_life_index']==1
    assert hit['weapon_snapshot']['item_id']==sword['item_id']
    assert hit['weapon_snapshot']['components']['minecraft:damage']==4
    old=t.call('GetDamageLedger',dict(snapshot_id=before));assert old['event_count']==0
    empty=dict(dimension_id='minecraft:overworld',xmin=-16,xmax=0,ymin=64,ymax=96,zmin=-16,zmax=16)
    assert t.ledger(region=empty)[0]['event_count']==0
    t.call('GetDamageLedger',dict(region_id='missing'),code='REGION_UNKNOWN')
    t.call('GetDamageLedger',dict(after=result['ledger_cursor']+1),code='CONFIG_INVALID')
    print('DAMAGE_LETHAL_CLAMP_WEAPON_REGION_SNAPSHOT_PASS')
finally:t.close()
