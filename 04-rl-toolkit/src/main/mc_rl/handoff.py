def resume(env,actor_uuid,actor_session_id,episode_id,seed):
    if env.closed or env.leases:
        raise RuntimeError('Resume requires an open environment without an attached actor')
    env._call('Observe')
    if env.world['episode_id']!=episode_id:
        raise RuntimeError('STALE_EPISODE')
    actor=next((a for a in env.world['actors'] if a['actor_uuid']==actor_uuid),None)
    plan=getattr(env,'plan',None)
    if plan and env.world['task_definition'].get('environment')!=plan.model_dump(mode='json',exclude_none=True):
        raise RuntimeError('CONFIG_INVALID: task environment mismatch')
    if actor is None or actor['species']!=(plan.actor_kind if plan else 'witch_r'):
        raise RuntimeError('ACTOR_KIND_UNSUPPORTED')
    if actor['life_state']!='ALIVE':raise RuntimeError('ACTOR_DEAD')
    lease=dict(actor_uuid=actor_uuid,actor_session_id=actor_session_id)
    env._call('Heartbeat',dict(actors=[lease]))
    env.actor,env.actor_session,env.reset_seed=actor_uuid,actor_session_id,seed
    env.leases.append(lease)
    if getattr(env,'observation_spec',None):env.synchronize()
    observation=env.observation()
    if not env.observation_space.contains(observation):
        raise RuntimeError('OBSERVATION_UNAVAILABLE')
    return observation,dict(env.identity(),tick=env.world['tick'],resumed=True)


from .handoff_transfer import transfer
