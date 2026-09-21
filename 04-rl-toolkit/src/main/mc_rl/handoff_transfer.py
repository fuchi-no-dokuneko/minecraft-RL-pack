from uuid import uuid4
from mc_contracts.heartbeat import Heartbeat


def transfer(env,controller_id):
    if env.closed:raise RuntimeError('Environment is closed')
    state=getattr(env,'pending_handoff',None)
    if state is None:
        if len(env.leases)!=1:raise RuntimeError('No attached actor to hand off')
        state=dict(controller_id=controller_id,phase='actor',lease=dict(env.leases[0]),
            actor_request_id=str(uuid4()),release_request_id=str(uuid4()))
        env.pending_handoff=state
    if state['controller_id']!=controller_id:raise RuntimeError('Handoff target already selected')
    if state['phase']=='actor':
        result=env._call('TransferActor',dict(state['lease'],next_controller_id=controller_id),state['actor_request_id'])
        ticket=dict(env.identity(),actor_uuid=env.actor,actor_session_id=result['actor_session_id'],
            tick=env.world['tick'],episode_seed=env.reset_seed,controller_id=controller_id)
        state.update(ticket=ticket,phase='environment')
        env.actor_session=ticket['actor_session_id']
        env.leases[:]=[dict(actor_uuid=env.actor,actor_session_id=env.actor_session)]
        env.heartbeat.close()
        env.heartbeat=Heartbeat(env.world,env.session,env.leases,str(env.client.http.base_url))
    if state['phase']=='environment':
        result=env._call('ReleaseEnvironment',dict(mode='FROZEN'),state['release_request_id'])
        state['ticket']['event_cursor']=result['event_cursor'];state['phase']='verify'
    env._call('Observe')
    ticket=state['ticket']
    actor=next((a for a in env.world['actors'] if a['actor_uuid']==ticket['actor_uuid']),None)
    if (actor is None or actor['actor_session_id']!=ticket['actor_session_id']
            or any(env.world[k]!=ticket[k] for k in ('incarnation','episode_id'))):
        raise RuntimeError('CONTROL_CONFLICT: handoff is no longer valid')
    env.heartbeat.close();env.leases.clear();env.client.close();env.closed=True
    state['phase']='complete'
    return dict(ticket)
