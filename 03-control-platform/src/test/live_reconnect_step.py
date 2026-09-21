import json
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4
from mc_contracts.client import Client
from reset_probe import ResetProbe
from reconnect_probe import proxy_drop,reconcile_event,wait_reconciled

t=ResetProbe('a','reconnect-step-trace');out={};path=Path('fan-out/reconnect-step-result.json')
try:
    t.call('Reset',dict(scene='castle_smoke',stop_spec=dict(castle_success=False)))
    t.call('SetConfig',dict(mode='FROZEN'));frame=t.acquire()
    before=t.world.copy();rid=str(uuid4());start=time.perf_counter()
    args=dict(expected_tick=0,n_ticks=60,actions=[dict(frame,move=dict(world_dx=0,world_dz=1))])
    def step():
        client=Client()
        try:return client.call(before,'Step',args,t.env,rid)
        except Exception as error:return dict(transport_error=repr(error))
        finally:client.close()
    with ThreadPoolExecutor(1) as pool:
        pending=pool.submit(step)
        while True:
            read=t.call('Observe')
            if t.world['mode']=='STEPPING' and t.world['tick']>0:break
            assert time.perf_counter()-start<5
            time.sleep(.05)
        out['interrupted_at']=t.world.copy();out['worker_pid']=proxy_drop()
        out['original_result']=pending.result(timeout=12)
    time.sleep(1.2)
    out['reconcile_event']=reconcile_event(t.client,t.world['world_uuid'],read['event_cursor'])
    t.world.update(wait_reconciled(t.client,before))
    assert t.world['episode_id']==before['episode_id'] and t.world['tick']==60
    assert t.world['mode']=='FROZEN' and t.actor()['actor_session_id']==frame['actor_session_id']
    status=t.client.http.get(f'/api/operations/{t.world["world_uuid"]}/{rid}').json()
    assert status['result']['code']=='OUTCOME_UNKNOWN',status
    retry=t.client.call(before,'Step',args,t.env,rid);assert retry['code']=='OUTCOME_UNKNOWN'
    t.call('Observe');assert t.world['tick']==60
    t.call('Reset');result=t.step(1,[frame]);assert result['actual_ticks']==1
    out.update(status='PASS',operation=status,retry=retry,recovery=result,seconds=time.perf_counter()-start)
    print('NATIVE_INFLIGHT_RECONNECT_FINISHES_QUOTA_ONCE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
