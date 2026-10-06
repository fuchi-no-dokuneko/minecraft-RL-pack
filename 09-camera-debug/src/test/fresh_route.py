"""Actual new-directory native JVM plus twenty routes through fresh Gym code."""
import hashlib,json,os
from pathlib import Path
import mc_platform.instances,mc_rl.env,mc_contracts.client

root=Path(os.environ['MC_FRESH_ROOT']);out=Path(os.environ['MC_FRESH_EVIDENCE'])
modules={m.__name__:m.__file__ for m in [mc_platform.instances,mc_rl.env,mc_contracts.client]}
assert all(Path(p).is_relative_to(root) for p in modules.values()),modules
manager=mc_platform.instances.InstanceManager(root);env=None
report=dict(modules=modules,platform='Attached existing HTTPS control platform',episodes=[])
try:
    state=manager.start('fresh-uat',int(os.environ.get('MC_FRESH_GAME_PORT','25565')),'full',settings=dict(view_distance=4,simulation_distance=4))
    report['instance']=state
    jar=root/'02-minecraft-runtime/data/fresh-uat/mods/runtime.jar'
    report['jar_sha256']=hashlib.sha256(jar.read_bytes()).hexdigest()
    client=mc_contracts.client.Client()
    try:client.wait_world(state['world_uuid'],state['incarnation'],timeout=180)
    finally:client.close()
    env=mc_rl.env.CastleEnv(state['world_uuid'],job_id='fresh-directory-uat')
    env.reset(seed=11);report['exact_steps']=[]
    for ticks in [1,10,100]:
        before=env.world['tick']
        row=env._call('Step',dict(expected_tick=before,n_ticks=ticks,actions=[]))
        assert row['actual_ticks']==ticks and env.world['tick']-before==ticks
        report['exact_steps'].append(dict(requested=ticks,actual=row['actual_ticks']))
    env._call('SetConfig',dict(mode='SPRINT'))
    for seed in range(101,121):
        env.reset(seed=seed);trace=dict(seed=seed,episode_id=env.world['episode_id'],steps=[])
        report['episodes'].append(trace)
        for _ in range(200):
            x,_,z=next(a for a in env.world['actors'] if a['actor_uuid']==env.actor)['position']
            action=3 if x<0 else 4 if x>=1 else 2 if z<0 else 1
            obs,reward,terminated,truncated,info=env.step(action)
            assert env.observation_space.contains(obs)
            trace['steps'].append(dict(action=action,reward=reward,**info))
            if terminated or truncated:break
        assert info['end_reason']=='SUCCESS',trace
        print('FRESH_ROUTE_PASS',seed,flush=True)
    report['status']='PASS'
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:
    if env:env.close()
    manager.stop('fresh-uat')
    (out/'native-routes.json').write_text(json.dumps(report,indent=2))
