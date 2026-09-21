import json
from pathlib import Path
from birth_template_case import BirthProbe,setup,birth

t=BirthProbe('a','birth-transaction-trace');result={};path=Path('fan-out/birth-transaction-result.json')
try:
    reference=setup(t,'human_s',11);frame=t.acquire('human_r')
    child,transaction,reply=birth(t,frame,reference)
    args=dict(expected_tick=0,n_ticks=1,actions=[dict(frame,operation=dict(
        action_type='reproduce',args=dict(block_pos=[-5,64,-10])))])
    retries=[t.call('Step',args,request_id=reply['request_id']) for _ in range(3)]
    assert all(r==reply for r in retries)
    assert len(t.world['transactions'])==1 and len(t.world['actors'])==3
    t.step(1,[dict(frame,operation=dict(action_type='trade_souls',args=dict(
        recipient_actor_uuid=reference['actor_uuid'],amount=1)))])
    before=t.world.copy()
    rejection=t.step(1,args['actions'],code='INSUFFICIENT_RESOURCE')
    t.call('Observe')
    for k in ('tick','actors','transactions'):assert t.world[k]==before[k],k
    assert t.world['actors'][0]['skills']['soul_balance']==9
    result.update(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
        birth=transaction,retries=retries,rejection=rejection,after=t.world)
    print('NATIVE_BIRTH_RETRY_ONCE_AND_RESOURCE_REJECTION_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
