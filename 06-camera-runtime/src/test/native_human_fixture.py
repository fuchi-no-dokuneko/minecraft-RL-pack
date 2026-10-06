import sys
from live_session import LiveWorld

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','native-human-fixture')
gun=dict(item_id='mc:tnt_cannon',count=1)
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='r',species='human_r',x=3,z=-14.5,yaw=0),
        dict(key='target',species='human_s',x=3,z=-12.1,yaw=180)],
        config=dict(initial_stock=[gun],tnt_break_blocks=False,day_minutes=600)))
    frame=t.acquire('human_r')
    t.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
        operation='withdraw',human_r_uuid=frame['actor_uuid'],item=gun)))])
    t.step(61)
    t.call('SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=frame['actor_uuid'],offset=[0,4,-5],fov=60))
finally:t.close()
print('NATIVE_HUMAN_FIXTURE_FROZEN')
