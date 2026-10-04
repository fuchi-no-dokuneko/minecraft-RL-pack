import time
from live_session import LiveWorld
from bug_scene_config import settings
from uat_recording import camera,start,stop,cleanup

t=LiveWorld('a','mc188-uat-overview')
try:
    t.call('Reset',dict(scene='gameplay',config=settings(),actors=[
        dict(key='witch',species='witch_r',x=32.5,z=19.5)]))
    assert t.world['castle_blocks']==1985
    camera(t,(42,111,17),(32,84,32),64)
    start('overview');time.sleep(12);print('overview',stop('overview'),flush=True)
finally:
    try:cleanup()
    finally:t.close()
