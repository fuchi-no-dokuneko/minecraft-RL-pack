import sys
from live_session import LiveWorld

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','native-storage-fixture')
stock=[dict(item_id='minecraft:iron_sword',count=1,components={'minecraft:damage':7,
    'minecraft:enchantments':{'levels':{'minecraft:sharpness':2}}}),
    dict(item_id='minecraft:oak_planks',count=130),dict(item_id='minecraft:apple',count=16)]
colors='white orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red black'.split()
extras=[color+'_'+material for material in ('wool','concrete') for color in colors]
extras+='stone cobblestone granite diorite andesite sand gravel oak_log birch_log spruce_log glass torch coal iron_ingot'.split()
stock.extend(dict(item_id='minecraft:'+item,count=1) for item in extras)
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='r',species='human_r',x=-2.5,z=-12.5,yaw=180),
        dict(key='peer',species='human_r',x=2.5,z=-12.5,yaw=180)],
        config=dict(initial_stock=stock,day_minutes=600)))
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=t.actor('human_r')['actor_uuid'],
        pose=dict(x=0,y=69,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)))
finally:t.close()
print('NATIVE_STORAGE_49_RECORD_FIXTURE_FROZEN')
