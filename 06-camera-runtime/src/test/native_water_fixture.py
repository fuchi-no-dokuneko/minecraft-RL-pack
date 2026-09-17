from gameplay_probe import GameplayProbe
from water_fixture import reset

t=GameplayProbe('b','native-water-fixture')
try:
    f=reset(t)
    t.call('SetCamera',dict(camera_id='uat',mode='third_person',actor_uuid=f['actor_uuid'],offset=[1.7,1.5,-1.7],fov=70))
finally:t.close()
print('NATIVE_WATER_FIXTURE_READY',flush=True)
