from weapon_probe import WeaponProbe
from uat_recording import camera

t=WeaponProbe('b','native-weapon-fixture')
try:
    t.setup()
    camera(t,(-6,72,-9),(3,64,-7),fov=60)
finally:t.close()
print('NATIVE_WEAPON_FIXTURE_READY',flush=True)
