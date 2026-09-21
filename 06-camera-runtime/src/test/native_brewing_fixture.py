from brewing_probe import BrewingProbe

t=BrewingProbe('b','native-brewing-fixture')
try:
    t.setup(opened=False)
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=t.frame['actor_uuid'],fov=70))
finally:t.close()
print('NATIVE_BREWING_FIXTURE_READY',flush=True)
