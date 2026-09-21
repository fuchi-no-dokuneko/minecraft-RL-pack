import math
from flight_probe import FlightProbe

t=FlightProbe('b','native-flight-fixture')
try:
    t.setup();dx,dz,dy=4,3,-1.7
    pose=dict(x=-3.5,y=67,z=-15.5,yaw=math.degrees(math.atan2(-dx,dz)),
        pitch=math.degrees(math.atan2(-dy,math.hypot(dx,dz))),fov=50)
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',pose=pose))
finally:t.close()
print('NATIVE_FLIGHT_FIXTURE_READY',flush=True)
