from gameplay_probe import GameplayProbe
from castle_goal_fixture import setup

t=GameplayProbe('b','native-castle-goal-fixture')
try:
    f=setup(t,'skeleton_r')
    t.step(1,[dict(f,look=dict(yaw=45,pitch=43))])
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=f['actor_uuid'],fov=70))
finally:t.close()
print('NATIVE_CASTLE_LEVER_FIXTURE_READY',flush=True)
