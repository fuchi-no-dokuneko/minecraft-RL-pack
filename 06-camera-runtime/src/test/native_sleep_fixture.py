from sleep_probe import SleepProbe

t=SleepProbe('b','native-sleep-fixture')
try:
    t.setup()
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=t.frame['actor_uuid'],fov=70))
finally:t.close()
print('NATIVE_SLEEP_FIXTURE_READY',flush=True)
