from .calls import available


def advance(env,frame,ticks):
    env.last_transition=None
    available(env)
    result=env._call('Step',dict(expected_tick=env.world['tick'],n_ticks=ticks,actions=[frame],
        observation=getattr(env,'observation_spec',{})))
    env.last_transition=result
    result.update(env.identity());result['episode_seed']=env.reset_seed
    info={k:result[k] for k in ('tick_start','tick_end','actual_ticks','end_reason','reward_terms','new_cells',
        'job_id','world_uuid','incarnation','episode_id','episode_seed')}
    return env.observation(),result['reward'],result['terminated'],result['truncated'],info
