import math
from weapon_probe import WeaponProbe

t=WeaponProbe('b','native-weapon-fixture')
try:
    t.setup()
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',pose=dict(x=10,y=72,z=-15.5,
        yaw=math.degrees(math.atan2(7,5.5)),pitch=math.degrees(math.atan2(7,math.hypot(7,5.5))),fov=55)))
finally:t.close()
print('NATIVE_WEAPON_FIXTURE_READY',flush=True)
