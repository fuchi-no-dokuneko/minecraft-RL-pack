import json
from pathlib import Path
import torch
from stable_baselines3 import DQN
from mc_rl.vector import WorldFactory,WorldVectorEnv
from mc_rl.provenance import TaggedReplayBuffer
from mc_rl.models import SB3Adapter
from mc_rl.vector_report import parameters
from collector_audit import Audit,replay_check


def main():
    torch.set_num_threads(1)
    worlds=[json.loads(Path(f'02-minecraft-runtime/data/{n}/instance.json').read_text())['world_uuid'] for n in ('a','b')]
    env=WorldVectorEnv([WorldFactory(w,'collector-proof') for w in worlds]);report={}
    try:
        env.seed(11);env.reset();terminal=[]
        for _ in range(200):
            _,_,dones,infos=env.step([0,0])
            if any(dones):
                assert all(dones)
                terminal=[dict(i['provenance']) for i in infos]
                assert all(i['TimeLimit.truncated'] and 'terminal_observation' in i for i in infos)
        assert len(terminal)==2 and all(t['tick_end']==2000 for t in terminal)
        _,_,dones,infos=env.step([0,0]);assert not any(dones)
        for old,new in zip(terminal,infos):
            assert new['tick_start']==0 and new['episode_id']!=old['episode_id']
        report['autoreset']=dict(terminal=terminal,following=[i['provenance'] for i in infos])
        for name in ('DQN','PPO'):
            if name=='DQN':
                model=DQN('MlpPolicy',env,replay_buffer_class=TaggedReplayBuffer,
                    buffer_size=256,batch_size=32,learning_starts=32,seed=11,device='cpu')
            else:
                model=SB3Adapter('PPO',env,n_steps=224,batch_size=32,n_epochs=2,seed=11,device='cpu').model
            before=parameters(model);audit=Audit()
            try:model.learn(448,callback=audit)
            finally:audit.save(f'fan-out/collector-{name}.json')
            delta=float((parameters(model)-before).abs().sum());assert delta>0
            buffer=model.replay_buffer if name=='DQN' else model.rollout_buffer
            count=replay_check(buffer,audit.rows) if name=='DQN' else buffer.provenance.size
            assert all(t and t['job_id']=='collector-proof' for t in buffer.provenance.flatten())
            if name=='PPO':
                for tag,row in zip(buffer.provenance.flatten(),audit.rows,strict=True):
                    assert all(tag[key]==row[key] for key in tag)
            report[name]=dict(parameter_delta=delta,transitions=len(audit.rows),tagged_entries=count,
                terminal_transitions=sum(r['done'] for r in audit.rows))
        print('NATIVE_TWO_WORLD_COLLECTOR_PASS',report)
    finally:
        env.close();Path('fan-out/collector-result.json').write_text(json.dumps(report,indent=2))


if __name__=='__main__':main()
