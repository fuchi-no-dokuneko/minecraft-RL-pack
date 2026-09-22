import json
from .models import AdapterError


IDENTITY=('world_uuid','incarnation','episode_id','tick','snapshot_id')


def checked(result):
    if result['code']!='OK':raise AdapterError(result['code'], upstream=result)
    return result


def observe(client, world_uuid, actor_uuid):
    world=next((w for w in client.worlds() if w['world_uuid']==world_uuid and w['connected']),None)
    if world is None:raise AdapterError('WORLD_UNAVAILABLE')
    state=checked(client.call(world,'Observe'))['observation']
    actor=next((a for a in state['actors'] if a['actor_uuid']==actor_uuid),None)
    if actor is None:raise AdapterError('ACTOR_UNKNOWN')
    if actor['species'] not in {'witch_r','human_r'}:raise AdapterError('ACTOR_KIND_UNSUPPORTED')
    return state,actor


def validate(request, state, actor):
    if state['incarnation']!=request.incarnation:raise AdapterError('WORLD_UNAVAILABLE')
    if state['episode_id']!=request.episode_id:raise AdapterError('STALE_EPISODE')
    if state['tick']!=request.expected_tick:raise AdapterError('STALE_TICK', actual_tick=state['tick'])
    if state['mode']!='FROZEN':raise AdapterError('WORLD_NOT_FROZEN')
    if actor['life_state']!='ALIVE':raise AdapterError('ACTOR_DEAD')
    if not request.actor_session_id or actor['actor_session_id']!=request.actor_session_id:
        raise AdapterError('CONTROL_CONFLICT')


def exported(state, actor, format):
    selected={k:v for k,v in actor.items() if k!='actor_session_id'}
    nearby=[{k:a[k] for k in ('actor_uuid','species','life_state','position','health')}
            for a in state['actors'] if a['actor_uuid']!=actor['actor_uuid']]
    result=dict(snapshot={k:state[k] for k in IDENTITY}, actor=selected, others=nearby,
                axes='x east, y up, z south; distances are blocks', day_cycle=state['day_cycle'])
    return result if format=='json' else json.dumps(result, ensure_ascii=False, indent=2)
