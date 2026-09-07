import json
from lab.parallel_env import MinecraftEnv
from lab.paths import ROOT

def test_role_capability_mask_and_server_refusal(live):
    path=ROOT/'server/config/content-config/species.json';original=path.read_bytes()
    env=MinecraftEnv(live.instance,reset_mode='soft')
    try:
        config=json.loads(original);config['humanoid']['abilities'].remove('summon')
        path.write_text(json.dumps(config));obs,_=env.reset(seed=712367)
        assert obs['human']['action_mask'][7]==0 and obs['advanced']['action_mask'][7]==1
        before=live.observe();lease=env.leases['human']
        r=live.call('SubmitAction',episode_id=before['data']['episode_id'],expected_tick=before['tick'],
          action={'actor_id':'human','lease':lease,'sequence':1,'kind':'ability','ability':'summon'})
        assert r['code']=='UNKNOWN_ABILITY' and live.observe()['data']['actors']==before['data']['actors']
        assert obs['human']['observation'].shape==obs['advanced']['observation'].shape==(8,)
    finally:
        env.close();path.write_bytes(original);live.call('InitScenario',data={'seed':712367})
