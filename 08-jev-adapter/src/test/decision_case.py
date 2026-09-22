import asyncio
from uuid import uuid4
from mcp_wire import call


async def run(t,jev,native,frame,format,execute,trace):
    t.call('Observe');actor=next(a for a in t.world['actors'] if a['actor_uuid']==frame['actor_uuid'])
    request={k:t.world[k] for k in ('world_uuid','incarnation','episode_id')}
    request.update(frame,env_session_id=t.env,request_id=str(uuid4()),expected_tick=t.world['tick'],
        n_ticks=10,state_format=format,instructions='Move this actor north now. North decreases world Z. Choose north.')
    name='jev_step' if execute else 'jev_decide'
    result,meta=await call(jev,name,dict(request=request),trace)
    if result['code'].startswith('JEV_'):return dict(status='BLOCKED',request=request,result=result)
    assert result['code']=='OK',result
    assert meta['request_id']==request['request_id'] and meta['actor_uuid']==frame['actor_uuid']
    assert result['wait_ticks']==0 and result['answer']['choice']=='north',result
    retried=await asyncio.gather(*(call(jev,name,dict(request=request),trace) for _ in range(2)))
    assert all(reply[0]==result for reply in retried)
    if execute:transition=result['transition']
    else:
        t.call('Observe');assert t.world['tick']==request['expected_tick']
        proposal=result['mcp_call']
        transition,_=await call(native,proposal['name'],proposal['arguments'],trace)
    assert transition['code']=='OK' and transition['actual_ticks']==10,transition
    assert transition['request_id']==request['request_id']
    t.world.update(transition['observation'])
    assert t.world['tick']==request['expected_tick']+10
    after=next(a for a in t.world['actors'] if a['actor_uuid']==frame['actor_uuid'])
    assert after['position'][2]<actor['position'][2],(actor['position'],after['position'])
    t.call('Observe');assert t.world['tick']==request['expected_tick']+10
    return dict(status='PASS',request=request,result=result,transition=transition,actor_after=after)
