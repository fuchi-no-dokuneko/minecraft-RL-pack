from mc_contracts.client import Client
from control_trace import action_event


def verify(world,before,trace,env):
    client=Client()
    try:events=client.call(world,'GetEvents',{},env)['events']
    finally:client.close()
    seen=set();out=[];position=before['actors'][0]['position']
    for row in trace:
        request=row.get('request')
        if not request or request['request_id'] in seen:continue
        seen.add(request['request_id'])
        frame={k:request[k] for k in ('actor_uuid','actor_session_id')}
        if row['tool']=='actor_move':frame['move']=request['args']
        else:frame['operation']=dict(action_type='cast_potion',args=request['args'])
        out.append(action_event(events,world,env,frame,request['request_id'],request['expected_tick'],position))
        position=row['result']['observation']['actors'][0]['position']
    assert len(out)==2 and len(seen)==2
    return out
