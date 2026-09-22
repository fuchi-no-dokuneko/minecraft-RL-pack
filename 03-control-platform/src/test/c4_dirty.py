from c4_fixture import GUN,TABLE,op


def dirty(t):
    initial=t.world['actors'];people=[a for a in initial if a['species']=='human_r']
    birth,buyer,fighter=[t.control(a['actor_uuid']) for a in people]
    witch=t.acquire('witch_r');guard=t.actor('human_s')['actor_uuid']
    t.call('SetConfig',dict(mode='SPRINT'))
    t.step(1,[op(birth,'reproduce',block_pos=[-5,64,-10]),
              op(buyer,'purchase',block_pos=[5,64,-10],soul_amount=20)])
    assert len(t.world['actors'])==7 and len(t.world['transactions'])==2
    t.step(1,[op(birth,'trade_souls',recipient_actor_uuid=guard,amount=1)])
    t.item(birth,TABLE);t.item(fighter,GUN)
    t.step(61)
    find=lambda:next(a for a in t.world['actors'] if a['actor_uuid']==fighter['actor_uuid'])
    for _ in range(3):
        if find()['life_state']=='DEAD':break
        t.step(5,[dict(op(fighter,'fire_tnt'),look=dict(yaw=0,pitch=0))])
        if find()['life_state']=='ALIVE':t.step(21)
    assert find()['life_state']=='DEAD','FIGHTER_DID_NOT_DIE'
    t.respawn(fighter);assert find()['life_index']==2
    if t.world['tick']<140:t.step(140-t.world['tick'])
    assert t.world['deaths'] and t.world['damage_ledger']['total_damage']>0
    assert t.actor('zombie_r')['life_index']>=2
    t.step(10,[op(birth,'set_patrol',human_s_uuid=guard,
        waypoints=[dict(x=-14,y=64,z=z) for z in (14,10)],dwell_ticks=20,loop=True),
        op(witch,'cast_potion',potion_kind='SUMMON',launch_direction=dict(x=0,y=-1,z=0))])
    assert len(t.world['actors'])>=10
    t.call('AddSpawnEffect',dict(region_id='score',multiplier=2,duration_ticks=1200))
    t.call('SetConfig',dict(hunger_enabled=False,shared_storage_enabled=False))
    t.call('ReplaceMaterials',dict(mapping={'minecraft:stone_bricks':'minecraft:deepslate_tiles'}))
    before=t.world.copy();t.release_actors()
    return before
