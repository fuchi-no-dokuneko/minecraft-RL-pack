import sys
from live_session import LiveWorld

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','native-self-fixture')
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=.5,z=-12.5),
        dict(key='h',species='human_r',x=2.5,z=-12.5)],config=dict(day_minutes=600)))
    witch=t.acquire();human=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.step(61);t.step(1,[dict(human,operation=dict(action_type='attack',args=dict(target_actor_uuid=witch['actor_uuid'])))])
    assert t.actor()['health']<t.actor()['max_health']
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=witch['actor_uuid'],
        pose=dict(x=.5,y=68.5,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)))
finally:t.close()
print('NATIVE_SELF_ABILITY_FIXTURE_FROZEN')
