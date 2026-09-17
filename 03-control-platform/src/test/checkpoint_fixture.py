from spawn_fixture import region

SWORD=dict(item_id='minecraft:iron_sword',count=1,components={
    'minecraft:damage':7,'minecraft:enchantments':{'levels':{'minecraft:sharpness':2}}})
TABLE=dict(item_id='minecraft:crafting_table',count=1)
STOCK=[SWORD,TABLE,dict(item_id='minecraft:apple',count=16)]


def setup(t):
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='r',species='human_r',x=-3,z=-13,souls=20),
        dict(key='s',species='human_s',x=8,z=-14),
        dict(key='w',species='witch_r',x=-12,z=-14),
        dict(key='z',species='zombie_r',x=-12,z=-10,dead=True)],config=dict(
            initial_stock=STOCK,initial_potions=0,pickup_species=[],day_minutes=1,
            night_minutes=[1,2],revive_cd_ticks=20,spawn_regions=[region('all',-16,16)])))
    f=t.acquire('human_r');t.acquire('witch_r')
    t.item(f,SWORD);t.item(f,TABLE)
    s=t.actor('human_s')['actor_uuid']
    t.step(1,[dict(f,operation=dict(action_type='trade_souls',args=dict(recipient_actor_uuid=s,amount=3)))])
    t.step(1,[dict(f,operation=dict(action_type='drop_souls',args=dict(amount=2)))])
    t.step(1,[dict(f,operation=dict(action_type='set_patrol',args=dict(human_s_uuid=s,
        waypoints=[dict(x=8,y=64,z=-14),dict(x=10,y=64,z=-14)],dwell_ticks=20,loop=True)))])
    t.call('ReplaceMaterials',dict(mapping={'minecraft:stone_bricks':'minecraft:deepslate_tiles'}))
    t.call('SetConfig',dict(hunger_enabled=False,mode='SPRINT',shared_storage_enabled=False))
    while t.world['tick']<1199:t.step(min(1000,1199-t.world['tick']))
    t.call('AddSpawnEffect',dict(region_id='all',multiplier=3,duration_ticks=11))
    return f
