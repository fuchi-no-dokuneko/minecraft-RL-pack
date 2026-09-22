"""Native inference/replay/update qualification; no resource monitoring."""
import argparse,json
from pathlib import Path
import torch
from mc_rl.capacity_frames import environment,timing
from mc_rl.capacity_learning import qualifies
from mc_rl.capacity_sampler import Sampler

p=argparse.ArgumentParser();p.add_argument('--world',default='b')
p.add_argument('--observation',choices=('structured','rgb'),default='structured')
p.add_argument('--rgb-encoder',choices=('compact','nature','pooled','strided'),default='compact')
p.add_argument('--output',type=Path,required=True);a=p.parse_args()
torch.set_num_threads(1)
instance=dict(json.loads(Path(f'02-minecraft-runtime/data/{a.world}/instance.json').read_text()),name=a.world)
config=dict(model='dqn',buffer_size=256,seed=11,step_ticks=10,action=0,observation=a.observation)
config['rgb_encoder']=a.rgb_encoder
env=environment(instance,config);out=dict(status='RUNNING',configuration=config,world_uuid=instance['world_uuid'])
try:
    obs,_=env.reset(seed=11);env._call('SetConfig',dict(mode='SPRINT'))
    sampler=Sampler(env,config);sampler.reset(obs);model=sampler.model.model
    before=[v.detach().clone() for v in model.policy.parameters()];episodes=set();frames=set()
    for i in range(1008):
        obs,reward,terminated,truncated,info=sampler.step();episodes.add(info['episode_id'])
        stages=timing(env)
        if a.observation=='rgb':
            frame=stages['frame_id'];assert frame not in frames;frames.add(frame)
        if terminated or truncated:
            obs,_=env.reset(seed=11);sampler.reset(obs)
        if (i+1)%100==0:print(a.observation,i+1,'native transitions',flush=True)
    state=sampler.summary();assert qualifies(config,state)
    delta=sum(float((x.detach()-y).abs().sum()) for x,y in zip(model.policy.parameters(),before))
    assert delta>0 and state['replay_entries']==256 and state['training_updates']==2
    tags=model.replay_buffer.provenance[:,0]
    assert all(t['world_uuid']==instance['world_uuid'] and t['episode_id'] in episodes for t in tags)
    assert all(t['tick_end']>t['tick_start'] for t in tags)
    out.update(status='PASS',transitions=1008,episodes=len(episodes),unique_frames=len(frames),
        parameter_delta=delta,model=state,replay_identity='256/256 matched')
except Exception as error:
    out.update(status='FAIL',error=repr(error));raise
finally:
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,indent=2))
    env.close()
print(json.dumps(out),flush=True)
