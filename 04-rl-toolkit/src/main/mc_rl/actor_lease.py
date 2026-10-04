def bind(env,target=None):
    actors={a['actor_uuid']:a for a in env.world['actors']}
    target=target or env.world['actors'][0]
    env.actor=target['actor_uuid']
    retained=[]
    for lease in list(env.leases):
        native=actors.get(lease['actor_uuid'],{})
        if native.get('actor_session_id')!=lease['actor_session_id']:
            continue
        if lease['actor_uuid']==env.actor:
            retained.append(lease)
        else:
            env._call('ReleaseActor',dict(lease,next_mode='EXTERNAL_WAIT'))
    env.leases[:]=retained
    if not retained:
        result=env._call('AcquireActor',dict(actor_uuid=env.actor,controller_id='gym:'+env.job_id))
        env.leases.append(dict(actor_uuid=env.actor,actor_session_id=result['actor_session_id']))
    env.actor_session=env.leases[0]['actor_session_id']
