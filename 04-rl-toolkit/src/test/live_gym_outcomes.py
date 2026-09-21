import json
from pathlib import Path
from mc_rl.env import CastleEnv

wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
actor=dict(key='witch_r',species='witch_r',x=.5,z=-.2)
cases=[('SUCCESS',dict(actors=[actor]),2),
    ('ACTOR_DEAD',dict(actors=[dict(actor,z=-12.5)],config=dict(
        species_attributes=dict(witch_r=dict(max_health=1)),
        scene_blocks=[dict(block='minecraft:lava',x=0,y=64,z=-13)])),0),
    ('TIME_LIMIT',dict(task_definition=dict(stop_spec=dict(tick_limit=7))),0)]
report=dict(cases=[])
try:
    for reason,options,action in cases:
        env=CastleEnv(wid,job_id='gym-outcomes')
        try:
            env._call('SetConfig',dict(mode='SPRINT'))
            env.reset(seed=11,options=options);transitions=[]
            for _ in range(20):
                obs,reward,terminated,truncated,info=env.step(action)
                assert env.observation_space.contains(obs)
                transitions.append(env.last_transition)
                if terminated or truncated:break
            assert info['end_reason']==reason,(reason,info)
            assert terminated==(reason!='TIME_LIMIT') and truncated==(reason=='TIME_LIMIT')
            assert info['tick_end']==env.world['tick']
            assert info['actual_ticks']<10
            if reason=='SUCCESS':assert info['reward_terms']['success']==20
            if reason=='ACTOR_DEAD':assert env.world['actors'][0]['life_state']=='DEAD'
            if reason=='TIME_LIMIT':assert info['tick_end']==7
            try:env.step(0)
            except RuntimeError as error:assert 'EPISODE_FINISHED' in str(error)
            else:raise AssertionError('Terminal episode advanced')
            assert env.last_transition is None
            report['cases'].append(dict(reason=reason,status='PASS',transitions=transitions))
        finally:env.close()
    report['status']='PASS';print('GYM_NATIVE_SUCCESS_DEATH_TIME_LIMIT_PASS',flush=True)
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/gym-outcomes-result.json').write_text(json.dumps(report,indent=2))
