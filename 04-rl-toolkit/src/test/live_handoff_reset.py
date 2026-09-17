import json
from pathlib import Path
from gymnasium.utils.env_checker import check_env
from stable_baselines3.common.env_checker import check_env as check_sb3
import numpy as np
from mc_rl.env import CastleEnv

world=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
env=CastleEnv(world,job_id='handoff-reset-regression')
report={}
try:
    env._call('SetConfig',dict(mode='SPRINT'))
    try:
        check_env(env,skip_render_check=True);report['gymnasium']='PASS'
    except AssertionError as error:
        report.update(gymnasium='FAIL',gymnasium_reason=str(error))
        assert str(error)=='Deterministic step info are not equivalent for the same seed and action'
    check_sb3(env);report['sb3']='PASS'
    runs=[]
    for _ in range(2):
        observation,identity=env.reset(seed=11);steps=[]
        for action in (2,2,0,3,4):
            observation,reward,terminated,truncated,info=env.step(action)
            assert env.observation_space.contains(observation)
            assert info['episode_id']==identity['episode_id'] and 'event_cursor' in info
            steps.append(dict(observation=observation.tolist(),reward=reward,terminated=terminated,
                truncated=truncated,info=info))
        runs.append(steps)
    for a,b in zip(*runs):
        assert np.array_equal(a['observation'],b['observation'])
        for key in ('reward','terminated','truncated'):assert a[key]==b[key]
        for key in ('tick_start','tick_end','actual_ticks','end_reason','reward_terms','new_cells'):
            assert a['info'][key]==b['info'][key]
        assert a['info']['episode_id']!=b['info']['episode_id']
    report.update(selected_replay='PASS',runs=runs)
    print('SB3_INTERFACE_AND_TWO_NATIVE_REPLAYS_PASS; GYMNASIUM',report['gymnasium'])
finally:
    env.close();env.close()
    Path('fan-out/gym-handoff-reset.json').write_text(json.dumps(report,indent=2))
raise SystemExit(int(report['gymnasium']!='PASS'))
