import httpx
from uuid import uuid4
from live_session import LiveWorld

t=LiveWorld('a','mc186-timeout')
try:
    t.call('Reset',dict(scene='castle_smoke'));t.call('SetConfig',dict(mode='FROZEN'))
    t.client.http.timeout=httpx.Timeout(.1)
    request=str(uuid4());args=dict(expected_tick=0,n_ticks=40,actions=[])
    result=t.call('Step',args,request_id=request)
    assert result['actual_ticks']==40 and result['tick_end']==40
    t.client.http.timeout=httpx.Timeout(12)
    replay=t.call('Step',args,request_id=request)
    assert replay==result
    t.call('Observe');assert t.world['tick']==40
    print('BUG_10_NATIVE_HTTP_TIMEOUT_RECOVERY_PASS')
finally:
    t.client.http.timeout=httpx.Timeout(12);t.close()
