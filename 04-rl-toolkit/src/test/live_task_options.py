import json
from pathlib import Path
from mc_rl.env import CastleEnv

wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
env=CastleEnv(wid,job_id='task-options');out={'resets':[]}
path=Path('fan-out/gym-task-options-result.json')
try:
    task=dict(exploration=.5,success=3,stop_spec=dict(tick_limit=7))
    for options in (dict(task_definition=task),None):
        obs,info=env.reset(seed=11,options=options)
        assert env.observation_space.contains(obs)
        obs,reward,terminated,truncated,info=env.step(2)
        assert env.observation_space.contains(obs) and not terminated and truncated
        assert info['actual_ticks']==7 and reward==.5*info['new_cells']
        assert env.world['task_definition']==task
        out['resets'].append(dict(options=options,result=env.last_transition))
    previous=env.world['episode_id']
    try:env.reset(options=dict(task_definition=dict(stop_spec=dict(tick_limit=-1))))
    except RuntimeError as error:assert 'CONFIG_INVALID' in str(error)
    else:raise AssertionError('invalid task accepted')
    assert env.world['episode_id']==previous
    env.reset(seed=11)
    assert env.step(0)[4]['actual_ticks']==7
    env.reset(seed=11,options={});result=env.step(2)
    assert result[4]['actual_ticks']==10 and not result[3]
    assert env.world['task_definition']['exploration']==.01
    out.update(status='PASS',default_result=env.last_transition)
    print('GYM_TASK_OPTIONS_RESET_RETENTION_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));env.close()
