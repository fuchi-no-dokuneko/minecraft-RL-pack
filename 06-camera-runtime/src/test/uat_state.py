import time
from live_session import LiveWorld
from uat_recording import camera,ready,start,stop,cleanup

t=LiveWorld('a','mc188-uat-state')
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='witch',species='witch_r',x=.5,z=-12.5)]))
    lease=t.acquire();camera(t,(.5,67,-15.5),(1.5,65,-12.5),60)
    start('state2');time.sleep(4)
    old=t.call('Observe')['observation']
    t.step(10,[dict(lease,move=dict(world_dx=1,world_dz=0,jump=False,sprint=False,sneak=False))])
    current=dict(t.world)
    retained=t.call('Observe',dict(snapshot_id=old['snapshot_id'],tick=0))
    assert retained['observation']==old
    t.world.update(current);ready(t);time.sleep(4)
    result=t.call('Step',dict(expected_tick=10,n_ticks=1,actions=[],
        observation=dict(required_fields=['blocks'])),code='OBSERVATION_UNAVAILABLE')
    assert result['actual_ticks']==1 and result['sampling']=='discard' and 'reward' not in result
    ready(t);time.sleep(4)
    t.call('SetConfig',dict(mode='PLAY'))
    t.call('ReleaseEnvironment',dict(mode='INVALID'),code='CONFIG_INVALID')
    t.call('Observe');assert t.world['mode']=='PLAY'
    time.sleep(3);t.call('SetConfig',dict(mode='FROZEN'));time.sleep(3)
    print('state2',stop('state2'),flush=True)
finally:
    try:cleanup()
    finally:t.close()
