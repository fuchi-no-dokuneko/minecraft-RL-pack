import sys
from live_session import LiveWorld

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','native-inventory-fixture')
stock=[dict(item_id='minecraft:crossbow',count=1),dict(item_id='minecraft:tnt',count=1),
       dict(item_id='minecraft:iron_chestplate',count=1,components={'minecraft:damage':4})]
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5,yaw=180)],
        config=dict(initial_stock=stock,day_minutes=600)))
    frame=t.acquire('human_r')
    for item in stock:
        t.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
            operation='withdraw',human_r_uuid=frame['actor_uuid'],item=item)))])
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=frame['actor_uuid'],
        pose=dict(x=.5,y=68.5,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)))
finally:t.close()
print('NATIVE_INVENTORY_FIXTURE_FROZEN')
