import time
from live_session import LiveWorld
from bug_scene_config import settings
from uat_recording import camera,ready,start,stop,cleanup

t=LiveWorld('a','mc188-uat-scene')
try:
    t.call('Reset',dict(scene='gameplay',config=settings(),actors=[
        dict(key='human-r',species='human_r',x=30.5,z=18.5),
        dict(key='human-s',species='human_s',x=34.5,z=18.5),
        dict(key='witch',species='witch_r',x=37.5,z=20.5)]))
    assert t.world['castle_blocks']==1985
    camera(t,(42,107,17),(32,84,32),48)
    start('castle');time.sleep(12);print('castle',stop('castle'),flush=True)
    camera(t,(32.5,84,19),(32.5,83,26),55)
    start('gateway');time.sleep(10);print('gateway',stop('gateway'),flush=True)
    lease=t.acquire('human_r')
    t.step(1,[dict(lease,look=dict(yaw=180,pitch=0))])
    camera(t,(31.5,82,16.2),(30.5,81,18.5),55)
    start('shield');time.sleep(4)
    t.step(10,[dict(lease,operation=dict(action_type='player_interact',
        args=dict(operation_id='use_item',hand='OFF_HAND')))])
    assert t.actor('human_r')['body']['blocking']
    ready(t);time.sleep(8);print('shield',stop('shield'),flush=True)
finally:
    try:cleanup()
    finally:t.close()
