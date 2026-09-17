def resume(env,actor_uuid,actor_session_id,episode_id,seed):
    if env.closed or env.leases:
        raise RuntimeError('Resume requires an open environment without an attached actor')
    if getattr(env,'observation_spec',None):
        raise NotImplementedError('RGB episode handoff is not yet qualified')
    env._call('Observe')
    if env.world['episode_id']!=episode_id:
        raise RuntimeError('STALE_EPISODE')
    actor=next((a for a in env.world['actors'] if a['actor_uuid']==actor_uuid),None)
    if actor is None or actor['species']!='witch_r':
        raise RuntimeError('ACTOR_KIND_UNSUPPORTED')
    if actor['life_state']!='ALIVE':raise RuntimeError('ACTOR_DEAD')
    lease=dict(actor_uuid=actor_uuid,actor_session_id=actor_session_id)
    env._call('Heartbeat',dict(actors=[lease]))
    env.actor,env.actor_session,env.reset_seed=actor_uuid,actor_session_id,seed
    env.leases.append(lease)
    observation=env.observation()
    if not env.observation_space.contains(observation):
        raise RuntimeError('OBSERVATION_UNAVAILABLE')
    return observation,dict(env.identity(),tick=env.world['tick'],resumed=True)


def transfer(env,controller_id):
    if env.closed or len(env.leases)!=1:raise RuntimeError('No attached actor to hand off')
    result=env._call('TransferActor',dict(env.leases[0],next_controller_id=controller_id))
    ticket=dict(env.identity(),actor_uuid=env.actor,actor_session_id=result['actor_session_id'],
        tick=env.world['tick'],episode_seed=env.reset_seed,controller_id=controller_id)
    env.pending_handoff=ticket
    env.leases.clear()
    released=env._call('ReleaseEnvironment',dict(mode='FROZEN'))
    ticket['event_cursor']=released['event_cursor']
    env.heartbeat.close();env.client.close();env.closed=True
    return ticket
