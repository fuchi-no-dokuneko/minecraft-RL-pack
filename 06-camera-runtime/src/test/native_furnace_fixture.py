from live_session import LiveWorld
from furnace_fixture import reset

t=LiveWorld('b','native-furnace-fixture')
try:
    f=reset(t,opened=False)
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=f['actor_uuid'],fov=70))
finally:t.close()
print('NATIVE_FURNACE_FIXTURE_READY',flush=True)
