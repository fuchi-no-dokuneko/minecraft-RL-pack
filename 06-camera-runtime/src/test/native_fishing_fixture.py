from gameplay_probe import GameplayProbe
from fishing_fixture import reset

t=GameplayProbe('b','native-fishing-fixture')
try:
    f=reset(t)
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=f['actor_uuid'],
        pose=dict(x=5.5,y=68,z=-8.5,yaw=180,pitch=40,fov=70,width=1920,height=1080)))
finally:t.close()
print('NATIVE_FISHING_FIXTURE_READY',flush=True)
