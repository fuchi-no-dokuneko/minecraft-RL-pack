import json
from pathlib import Path
from gymnasium.utils.env_checker import check_env
from stable_baselines3.common.env_checker import check_env as sb3_check
from actor_env_probe import Probe,task,moving

out=dict(checks=[]);env=None
try:
    for kind in ('witch_r','human_r'):
        env=Probe(task(kind,moving(),1),'actor-env-'+kind)
        obs,_=env.reset(seed=11,options=dict(actors=[dict(key='controlled',species=kind,x=-8,z=-12,souls=5)]))
        check_env(env,skip_render_check=True);sb3_check(env,warn=True)
        for i in range(50):
            obs,_,_,_,info=env.step(i%5);assert env.observation_space.contains(obs)
            assert info['actual_ticks']==1
        before=env.world['tick']
        try:env.step(99)
        except ValueError:pass
        else:raise AssertionError('undeclared action accepted')
        assert env.last_transition is None
        env._call('Observe');assert env.world['tick']==before
        assert env.world['task_definition']['environment']==env.plan.model_dump(mode='json',exclude_none=True)
        out['checks'].append(dict(kind=kind,status='PASS',tick=before,space=str(env.observation_space)))
        env.close();env=None
    out['status']='PASS';print('NATIVE_WITCH_HUMAN_ACTOR_ENV_GYM_SB3_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if env:env.close()
    Path('fan-out/actor-env-result.json').write_text(json.dumps(out,indent=2))
