from .env_spaces import action
import grpc


def advance(env,actions):
    before=list(env.agents);info={a:{} for a in before}
    try:
        return run_step(env,actions,before,info)
    except (grpc.RpcError,RuntimeError) as exc:
        observations=env._obs();env.agents=[]
        reason=exc.code().name if isinstance(exc,grpc.RpcError) else 'RPC_REJECTED'
        return observations,{a:0. for a in before},{a:False for a in before},\
          {a:True for a in before},{a:{'truncation_reason':reason} for a in before}


def run_step(env,actions,before,info):
    actors=env._actors()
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
    env.snapshot=env.client.call('Step',expected_tick=env.snapshot['tick'],ticks=1)
    if not env.snapshot['ok']:raise RuntimeError(env.snapshot)
    env.cycles+=1;alive=env._actors()
    for actor_id,value in alive.items():
        slot=value.get('training_slot','')
        if slot in env.possible_agents and slot not in env.mapping:
            env.mapping[slot]=actor_id
            lease=env.client.call('AcquireControl',actor_id=actor_id,controller='RL')
            if not lease['ok']:raise RuntimeError(lease)
            env.leases[slot]=lease['data']['lease'];env.sequences[slot]=0
            env.agents.append(slot);before.append(slot);info[slot]={'birth':True}
    observations=env._obs()
    terminated={a:env.mapping[a] not in alive for a in before}
    truncated={a:env.cycles>=env.max_cycles and not terminated[a] for a in before}
    rewards={a:-1. if terminated[a] else 0.01 for a in before}
    env.agents=[a for a in before if not terminated[a] and not truncated[a]]
    return observations,rewards,terminated,truncated,info
