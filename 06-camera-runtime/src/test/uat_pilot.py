import sys,time
from live_session import LiveWorld
from bug_scene_config import settings
from uat_recording import camera,start,stop,cleanup

t=LiveWorld('a','mc187-uat-pilot')
clip=sys.argv[1] if len(sys.argv)>1 else 'pilot'
try:
    t.call('Reset',dict(scene='gameplay',config=settings(),actors=[
        dict(key='shield',species='human_r',x=30.5,z=18.5),
        dict(key='witch',species='witch_r',x=34.5,z=18.5)]))
    camera(t,(35,83,11),(31.5,81,18.5),48)
    start(clip);time.sleep(5)
    lease=t.acquire('human_r')
    t.step(10,[dict(lease,look=dict(yaw=180,pitch=0),operation=dict(
        action_type='player_interact',args=dict(operation_id='use_item',hand='OFF_HAND')))])
    time.sleep(5);print(stop(clip))
finally:
    try:cleanup()
    finally:t.close()
