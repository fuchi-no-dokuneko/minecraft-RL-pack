from lab.parallel_env import MinecraftEnv

def test_task_success_and_time_limit(live):
    env=MinecraftEnv(live.instance,reset_mode='soft',max_cycles=3,
      task={'success':{'actor_id':'human','axis':'z','maximum':5.75}})
    try:
        observations,_=env.reset(seed=712367)
        state=live.observe()['data']['actors']
        actors={a['actor_id']:a for a in state}
        for slot,actor_id in env.mapping.items():
            assert observations[slot]['observation'][3]==actors[actor_id]['health']
        _,reward,term,trunc,info=env.step({'human':1,'advanced':0})
        assert all(term.values()) and not any(trunc.values()) and not env.agents
        assert reward['human']==1 and info['human']['termination_reason']=='TASK_SUCCESS'
        env.task={'success':None};env.max_cycles=1;env.reset(seed=712367)
        _,_,term,trunc,info=env.step({a:0 for a in env.agents})
        assert not any(term.values()) and all(trunc.values())
        assert info['human']['truncation_reason']=='TIME_LIMIT'
    finally:env.close()
