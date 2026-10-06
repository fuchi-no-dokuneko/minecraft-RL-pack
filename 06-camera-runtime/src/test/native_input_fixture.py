import sys
from live_session import LiveWorld

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','native-input-fixture')
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='witch',species='witch_r',x=-4,z=-12,yaw=180),
        dict(key='human',species='human_r',x=4,z=-12,yaw=180)],
        config=dict(initial_potions=2,day_minutes=600)))
    t.call('SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=t.actor()['actor_uuid'],offset=[0,4,-5],fov=60))
finally:t.close()
print('NATIVE_INPUT_FIXTURE_FROZEN')
