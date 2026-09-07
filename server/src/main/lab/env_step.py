from .env_spaces import action

def advance(env,actions):
    import grpc
    before=list(env.agents);actors=env._actors();info={a:{} for a in before}
    for slot,index in actions.items():
        if slot not in before:continue
        cmd=action(int(index),actors[env.mapping[slot]],actors)
        if cmd:
            env.sequences[slot]+=1
            result=env.client.call('SubmitAction',expected_tick=env.snapshot['tick'],
              episode_id=env.snapshot['data']['episode_id'],action={**cmd,
              'actor_id':env.mapping[slot],'lease':env.leases[slot],
              'sequence':env.sequences[slot]})
            info[slot]['action_result']=result['code']
    try:
        env.snapshot=env.client.call('Step',expected_tick=env.snapshot['tick'],ticks=1)
        if not env.snapshot['ok']:raise RuntimeError(env.snapshot)
    except grpc.RpcError as exc:
        observations=env._obs();env.agents=[]
        return observations,{a:0. for a in before},{a:False for a in before},\
          {a:True for a in before},{a:{'truncation_reason':exc.code().name} for a in before}
    env.cycles+=1;alive=env._actors();observations=env._obs()
    terminated={a:env.mapping[a] not in alive for a in before}
    truncated={a:env.cycles>=env.max_cycles and not terminated[a] for a in before}
    rewards={a:-1. if terminated[a] else 0.01 for a in before}
    env.agents=[a for a in before if not terminated[a] and not truncated[a]]
    return observations,rewards,terminated,truncated,info
