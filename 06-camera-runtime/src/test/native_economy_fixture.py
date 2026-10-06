from live_session import LiveWorld

SWORD=dict(item_id='minecraft:iron_sword',count=1,components={'minecraft:damage':7,
    'minecraft:enchantments':{'levels':{'minecraft:sharpness':2}}})
ARMOR=dict(item_id='minecraft:diamond_chestplate',count=1,components={'minecraft:damage':9,
    'minecraft:enchantments':{'levels':{'minecraft:unbreaking':3}}})

def setup():
    t=LiveWorld('b','native-economy-fixture')
    try:
        t.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key='birth',species='human_r',x=-4.5,z=-12.5,yaw=0,pitch=20.5,souls=20),
            dict(key='buyer',species='human_r',x=5.5,z=-12.5,yaw=0,pitch=20.5,souls=40)],
            config=dict(day_minutes=600,pickup_species=[],initial_stock=[],purchase_buckets=[
                dict(bucket_id='iron',min_souls=10,items=[dict(value=SWORD,weight=1)]),
                dict(bucket_id='diamond',min_souls=20,items=[dict(value=ARMOR,weight=1)])])))
        t.call('SetCamera',dict(camera_id='uat',mode='first_person',
            actor_uuid=t.actor('human_r')['actor_uuid'],fov=70))
        return t.world.copy()
    finally:t.close()

if __name__=='__main__':setup();print('NATIVE_ECONOMY_FIXTURE_READY',flush=True)
