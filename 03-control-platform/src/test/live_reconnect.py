import json
import time
from pathlib import Path
from reset_probe import ResetProbe
from reconnect_probe import proxy_drop,restart_platform,wait_reconciled,reconcile_event

t=ResetProbe('a','reconnect-trace');out={};path=Path('fan-out/reconnect-result.json')
try:
    t.call('Reset',dict(scene='castle_smoke',task_definition=dict(exploration=.5,success=3)))
    frame=t.acquire();frame['move']=dict(world_dx=0,world_dz=1)
    first=t.step(10,[frame]);before=t.world.copy();start=time.perf_counter()
    out['worker_pid']=proxy_drop()
    time.sleep(1.2)
    out['reconcile_event']=reconcile_event(t.client,t.world['world_uuid'],first['event_cursor'])
    t.world.update(wait_reconciled(t.client,before))
    assert t.world['episode_id']==before['episode_id'] and t.world['tick']==10
    assert t.actor()['actor_session_id']==frame['actor_session_id']
    t.call('Heartbeat',dict(actors=t.leases));moved=t.step(10,[frame])
    assert moved['reward']==.5*moved['new_cells'] and moved['actual_ticks']==10
    out['transport']=dict(seconds=time.perf_counter()-start,before=before,after=t.world.copy(),step=moved)
    t.heartbeat.close();before=t.world.copy();old_env=t.env
    out['restart']=restart_platform();t.world.update(wait_reconciled(t.client,before))
    assert t.world['episode_id']==before['episode_id'] and t.world['tick']==20
    assert not t.actor()['actor_session_id'] and t.actor()['controller']=='EXTERNAL_WAIT'
    t.call('Heartbeat',dict(actors=t.leases),code='CONTROL_CONFLICT')
    t.leases.clear();result=t.call('AcquireEnvironment',dict(job_id='reconnected',mode='TRAINING'))
    t.env=result['env_session_id'];assert t.env!=old_env
    t.step(1,[frame],code='CONTROL_CONFLICT')
    new=t.acquire();new['move']=frame['move'];result=t.step(10,[new])
    assert result['reward']==.5*result['new_cells']
    t.release_actors()
    t.call('Reset');t.step(1)
    out.update(status='PASS',replacement=new,recovered=t.world,step=result)
    print('NATIVE_LINK_RECONNECT_LEASE_RECOVERY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
