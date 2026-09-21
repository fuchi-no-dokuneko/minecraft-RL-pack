from enchant_probe import EnchantProbe

t=EnchantProbe('b','native-enchant-fixture')
try:
    t.setup()
    t.step(1,[dict(t.use('close_container'),look=dict(yaw=0,pitch=25))])
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=t.frame['actor_uuid'],fov=70))
finally:t.close()
print('NATIVE_ENCHANT_FIXTURE_READY',flush=True)
