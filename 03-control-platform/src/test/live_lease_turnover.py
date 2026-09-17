import json,time
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('b','lease-turnover-trace');result=Path('fan-out/lease-turnover-result.json')
result.unlink(missing_ok=True)
try:
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='w',species='witch_r',x=.5,z=-12.5),
        dict(key='h',species='human_r',x=-4.5,z=-12.5)]))
    for i in range(10):
        t.acquire('witch_r');t.acquire('human_r')
        assert t.heartbeat.error is None,t.heartbeat.error
        t.release_actors()
    t.acquire('witch_r');t.acquire('human_r')
    before=t.world['tick'];time.sleep(6)
    assert t.heartbeat.error is None,t.heartbeat.error
    t.call('Observe');assert t.world['tick']==before
    t.step(1,[dict(t.leases[0])]);assert t.world['tick']==before+1
    result.write_text(json.dumps(dict(status='PASS',turnovers=10,actors_per_turnover=2,
        wait_seconds=6,waiting_tick_delta=0,step_ticks=1,
        world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id']),indent=2))
    print('NATIVE_LEASE_TURNOVER_WAIT_PASS',flush=True)
except Exception as e:
    result.write_text(json.dumps(dict(status='FAIL',error=str(e),heartbeat_error=t.heartbeat.error),indent=2));raise
finally:t.close()
