from live_session import LiveWorld
from recipe_fixture import reset

t=LiveWorld('b','native-recipes-fixture')
try:
    frame=reset(t)
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=frame['actor_uuid'],
        pose=dict(x=.5,y=69,z=-15.5,yaw=0,pitch=50,fov=60,width=1920,height=1080)))
finally:t.close()
print('NATIVE_RECIPE_FIXTURE_FROZEN',flush=True)
