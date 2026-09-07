from .training_config import completed

def finish(env,before,info,alive):
    observations=env._obs();success=completed(env.task,alive)
    dead={a:env.mapping[a] not in alive for a in before}
    terminated={a:dead[a] or success for a in before}
    truncated={a:env.cycles>=env.max_cycles and not terminated[a] for a in before}
    rewards={a:-1. if dead[a] else 1. if success else 0.01 for a in before}
    for a in before:
        if terminated[a]:info[a]['termination_reason']='ACTOR_DEATH' if dead[a] else 'TASK_SUCCESS'
        if truncated[a]:info[a]['truncation_reason']='TIME_LIMIT'
    env.agents=[a for a in before if not terminated[a] and not truncated[a]]
    return observations,rewards,terminated,truncated,info
