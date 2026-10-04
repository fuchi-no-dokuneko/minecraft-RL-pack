import time
from live_session import LiveWorld
from bug_scene_config import settings
from uat_recording import camera,ready,start,stop,cleanup

t=LiveWorld('a','mc188-uat-target')
try:
    config=settings()
    config['castle_template'].update(template_id='inline',blocks=[[0,0,0],[0,1,0]],
        entrance=[0,0,-3],center=[0,0,-2],material='minecraft:diamond_block')
    config['target_region'].update(zmin=30,zmax=31)
    t.call('Reset',dict(scene='gameplay',config=config,stop_spec=dict(castle_success=True,tick_limit=500),
        actors=[dict(key='witch',species='witch_r',x=32.5,z=29.5)]))
    lease=t.acquire();camera(t,(35,84,27),(32.5,81,30.5),55)
    start('target');time.sleep(3)
    result=t.step(20,[dict(lease,move=dict(world_dx=0,world_dz=1,jump=False,sprint=False,sneak=False))])
    assert result['terminated'] and result['end_reason']=='SUCCESS' and result['actual_ticks']==7
    ready(t);time.sleep(5);print('target',stop('target'),flush=True)
finally:
    try:cleanup()
    finally:t.close()
