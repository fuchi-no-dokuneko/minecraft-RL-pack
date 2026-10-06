import json,sys,os
import subprocess
from pathlib import Path
import torch
from stable_baselines3 import DQN
from mc_rl.rgb_env import RgbEnv
from mc_rl.provenance import TaggedReplayBuffer,ProvenanceCallback

torch.set_num_threads(2)
name=sys.argv[1] if len(sys.argv)>1 else 'a'
instance=json.loads(Path(f'02-minecraft-runtime/data/{name}/instance.json').read_text());wid=instance['world_uuid']
env=RgbEnv(wid);calls=[];original=env.client.call


def record(*args,**kwargs):
    result=original(*args,**kwargs)
    calls.append(dict(operation=args[1],result={k:v for k,v in result.items() if k!='frame'}))
    return result


env.client.call=record
result={}
try:
    env._call('SetConfig',dict(mode='SPRINT'))
    model=DQN('CnnPolicy',env,buffer_size=8,batch_size=2,learning_starts=8,
              replay_buffer_class=TaggedReplayBuffer,train_freq=1,gradient_steps=0,seed=11,device='cpu',verbose=0)
    model.learn(total_timesteps=1,callback=ProvenanceCallback())
    before=model.replay_buffer.size();tick=env.world['tick']
    subprocess.run(['06-camera-runtime/start.sh','--context','train','--stop'],check=True,timeout=25)
    try:
        model.learn(total_timesteps=1,reset_num_timesteps=False,callback=ProvenanceCallback())
        raise AssertionError('missing observation was accepted')
    except RuntimeError as error:
        assert 'OBSERVATION_UNAVAILABLE' in str(error),str(error)
    failed=next(c['result'] for c in reversed(calls) if c['operation']=='Step')
    assert failed['code']=='OBSERVATION_UNAVAILABLE' and failed['sampling']=='discard'
    assert failed['actual_ticks']==10 and failed['tick_end']==tick+10
    after=model.replay_buffer.size();assert before==after==1,(before,after)
    assert env.image is None and env.frame_info is None and env.last_transition is None
    observed=env._call('Observe')['observation'];assert observed['tick']==tick+10
    result=dict(status='PASS',failed_operation=failed,replay_before=before,replay_after=after,
                invalid_transitions_added=after-before,observed_tick=observed['tick'])
    print('NATIVE_RGB_TIMEOUT_REPLAY_DISCARD_PASS',before,after,observed['tick'])
finally:
    Path('fan-out/rgb-collector-timeout.json').write_text(json.dumps(dict(result=result,calls=calls),indent=2))
    env.close()
    subprocess.run(['06-camera-runtime/start.sh','--context','train'],check=True,timeout=10,
        env=dict(os.environ,MC_SERVER_ADDRESS=f"127.0.0.1:{instance['port']}"))
    subprocess.run([sys.executable,'06-camera-runtime/src/test/wait_render_worker.py',name,'train'],check=True,timeout=200)
