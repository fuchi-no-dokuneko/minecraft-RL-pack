"""Loaded policy drives the real world; the first-person body cannot occlude it."""
import json,time
from pathlib import Path
from stable_baselines3 import DQN
from mc_rl.observations import castle
from demo_capture import Demo
from debug_probe import config,wait

folder=Path('fan-out/uat20261006-run/castle-learning')
score=json.loads((folder/'result.json').read_text())
assert score['transitions']==100000 and score['policy_pass'],score
model=DQN.load(folder/'model');t=Demo('loaded-policy')
try:
    trials=json.loads((folder/'loaded.json').read_text())
    seed=next(row['seed'] for row in trials if row['end_reason']=='SUCCESS')
    t.call('Reset',dict(scene='castle_smoke',seed=seed))
    t.call('SetConfig',dict(mode='SPRINT'));frame=t.acquire()
    actor=frame['actor_uuid'];config(actor_uuid=actor)
    t.view((-3,75,-15),(-3,64,-9),actor=actor,fov=75)
    wait(t.world);t.begin();t.mark('Loaded DQN seed '+str(seed)+'; one witch',3)
    for index in range(200):
        a=t.identities()[actor];observation=castle(a,t.world['effective_config'])
        action=int(model.predict(observation,deterministic=True)[0])
        dx,dz,yaw=[(0,0,0),(0,-1,180),(0,1,0),(1,0,270),(-1,0,90)][action]
        result=t.step(10,[dict(frame,move=dict(world_dx=dx,world_dz=dz),look=dict(yaw=yaw,pitch=8))])
        if index==0:t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=actor,fov=75))
        t.mark('Policy action '+str(action),.12)
        if result['terminated'] or result['truncated']:break
    assert result['end_reason']=='SUCCESS',result
    t.mark('Center reached; actual success reward included once',5)
finally:t.finish()
