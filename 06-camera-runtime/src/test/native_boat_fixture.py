from gameplay_probe import GameplayProbe
from boat_fixture import reset
import sys

t=GameplayProbe('b','native-boat-fixture')
try:
    frame,boat=reset(t,wide='--wide' in sys.argv)
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=frame['actor_uuid'],
        pose=dict(x=-3,y=68,z=-15,yaw=305,pitch=35,fov=60,width=1920,height=1080)))
finally:t.close()
print('NATIVE_BOAT_FIXTURE_READY',flush=True)
