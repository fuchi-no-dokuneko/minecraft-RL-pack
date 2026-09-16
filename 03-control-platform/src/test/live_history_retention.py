import json
from pathlib import Path
from uuid import uuid4
import httpx
from live_session import LiveWorld

t=LiveWorld('b','history-retention-native')
try:
    t.call('Reset',dict(scene='castle_smoke',seed=11));t.acquire()
    t.call('SetConfig',dict(mode='SPRINT'))
    first_request=None;last=None
    with Path('fan-out/history-retention-steps.jsonl').open('w') as log:
        for index in range(640):
            key=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[])
            result=t.client.call(t.world,'Step',args,t.env,key)
            log.write(json.dumps(dict(request_id=key,args=args,result=result))+'\n')
            assert result['code']=='OK' and result['actual_ticks']==1
            t.world.update(result['observation'])
            if first_request is None:first_request=(key,args)
            last=(key,args,result)
    assert t.world['tick']==640
    with httpx.Client(verify=False,trust_env=False) as client:
        status=client.get(f'https://127.0.0.1:8443/api/operations/{t.world["world_uuid"]}/{first_request[0]}').json()
    assert status==dict(status='OUTCOME_UNKNOWN',reason='RESULT_EXPIRED'),status
    for _ in range(3):
        t.call('Step',first_request[1],code='STALE_REQUEST',request_id=first_request[0])
    assert t.call('Step',last[1],request_id=last[0])==last[2]
    t.call('Observe');assert t.world['tick']==640
    t.call('Reset',dict(scene='castle_smoke',seed=11))
    # Even an updated episode cannot reuse an expired operation ID.
    t.call('Step',first_request[1],code='STALE_REQUEST',request_id=first_request[0])
    t.call('Observe');assert t.world['tick']==0
    Path('fan-out/history-retention-native-result.json').write_text(json.dumps(dict(
        status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
        steps=640,retry_code='STALE_REQUEST',tick_before_reset=640,tick_after_reset=0,
        operation_status=status),indent=2))
    print('NATIVE_RETRY_RETENTION_AND_RESET_IDENTITY_GUARD_PASS')
finally:t.close()
