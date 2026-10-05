import json
from pathlib import Path
from semantic_checker import check_env
from stable_baselines3.common.env_checker import check_env as check_sb3
import numpy as np
from mc_rl.env import CastleEnv

world=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
env=CastleEnv(world,job_id='handoff-reset-regression')
report={}
try:
    env._call('SetConfig',dict(mode='SPRINT'))
    check_env(env,skip_render_check=True);report['gymnasium']='PASS'
    check_sb3(env);report['sb3']='PASS'
    runs=[]
    for _ in range(2):
        observation,identity=env.reset(seed=11);steps=[]
        for action in (2,2,0,3,4):
            observation,reward,terminated,truncated,info=env.step(action)
            assert env.observation_space.contains(observation)
            tag=env.transition_metadata()
            assert tag['episode_id']==identity['episode_id'] and 'event_cursor' in tag
            assert info['episode_id']==tag['episode_id']
            steps.append(dict(observation=observation.tolist(),reward=reward,terminated=terminated,
                truncated=truncated,info=info,provenance=tag))
        runs.append(steps)
    for a,b in zip(*runs):
        assert np.array_equal(a['observation'],b['observation'])
        for key in ('reward','terminated','truncated'):assert a[key]==b[key]
        assert {k:v for k,v in a['info'].items() if k!='episode_id'}=={
            k:v for k,v in b['info'].items() if k!='episode_id'}
        assert a['provenance']['episode_id']!=b['provenance']['episode_id']
    report.update(selected_replay='PASS',runs=runs)
    print('SB3_INTERFACE_AND_TWO_NATIVE_REPLAYS_PASS; GYMNASIUM',report['gymnasium'])
finally:
    env.close();env.close()
    Path('fan-out/gym-collector-reset.json').write_text(json.dumps(report,indent=2))
raise SystemExit(int(report['gymnasium']!='PASS'))
