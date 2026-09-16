from lab.parallel_env import MinecraftEnv

def test_dynamic_slot_birth_death_and_exhaustion(live):
    env=MinecraftEnv(instance=live.instance,reset_mode="soft");observations,_=env.reset(seed=712367)
    try:
        live.call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'})
        before=live.observe();lease=env.leases['human']
        command={'actor_id':'human','lease':lease,'sequence':1,'kind':'ability',
          'ability':'breed','target_id':'monster'}
        result=live.call('SubmitAction',expected_tick=before['tick'],
          episode_id=before['data']['episode_id'],action=command)
        assert result['ok'],result
        env.sequences['human']=1
        for _ in range(10):observations,_,_,_,_=env.step({a:0 for a in env.agents})
        assert env.possible_agents==['advanced','human','reserved']
        assert set(env.agents)==set(env.possible_agents)
        assert env.mapping['reserved'].startswith('child-')
        assert all(o['observation'].shape==(8,) for o in observations.values())
        for _ in range(20):env.step({a:0 for a in env.agents})
        before=live.call('Observe',actor_id='human')['data']
        state=live.observe();command['sequence']=2
        result=live.call('SubmitAction',expected_tick=state['tick'],
          episode_id=state['data']['episode_id'],action=command)
        assert result['code']=='TRAINING_SLOT_CAP:1'
        assert live.call('Observe',actor_id='human')['data']==before
        live.call('Fixture',data={'op':'damage','actor_id':'human','amount':100})
        obs,_,terminated,truncated,_=env.step({a:0 for a in env.agents})
        assert terminated['human'] and not truncated['human']
        assert 'human' not in env.agents and obs['human']['observation'].shape==(8,)
    finally:env.close()
