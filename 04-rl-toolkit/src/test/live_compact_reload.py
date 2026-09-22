"""Native trained compact CNN save/load and post-load action check."""
import argparse,json
from pathlib import Path
import torch
from stable_baselines3 import DQN
from mc_rl.capacity_frames import environment
from mc_rl.capacity_sampler import Sampler

p=argparse.ArgumentParser();p.add_argument('--encoder',choices=('compact','pooled','strided'),default='compact')
p.add_argument('--output',type=Path,default=Path('fan-out/mc170-compact'));args=p.parse_args()
torch.set_num_threads(1)
instance=dict(json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text()),name='b')
config=dict(model='dqn',seed=11,buffer_size=256,observation='rgb',rgb_encoder=args.encoder,action=0,step_ticks=10)
env=environment(instance,config)
try:
    obs,_=env.reset(seed=11);env._call('SetConfig',dict(mode='SPRINT'))
    sampler=Sampler(env,config);sampler.reset(obs);m=sampler.model.model
    m.learning_starts=0  # Short reload fixture; capacity retains 1000.
    before=[p.detach().clone() for p in m.policy.parameters()]
    for _ in range(4):
        obs,_,terminated,truncated,_=sampler.step()
        if terminated or truncated:obs,_=env.reset(seed=11);sampler.reset(obs)
    delta=sum(float((p.detach()-v).abs().sum()) for p,v in zip(m.policy.parameters(),before))
    assert delta>0 and m._n_updates==1
    path=Path(str(args.output)+'-model.zip');path.parent.mkdir(parents=True,exist_ok=True);m.save(path)
    restored=DQN.load(path,env=env,device='cpu')
    assert all(torch.equal(v,restored.policy.state_dict()[k]) for k,v in m.policy.state_dict().items())
    a=int(m.predict(obs,deterministic=True)[0]);b=int(restored.predict(obs,deterministic=True)[0]);assert a==b
    following,_,_,_,info=env.step(b);assert env.observation_space.contains(following)
    out=dict(status='PASS',reload_fixture_learning_starts=0,updates=1,parameter_delta=delta,
        model_bytes=path.stat().st_size,action=b,tick_end=info['tick_end'],
        identity=env.identity(),frame=env.frame_info['frame_id'],update_ms=sampler.timings['learning_ms'])
    out['encoder']=args.encoder
    Path(str(args.output)+'-reload.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
finally:env.close()
