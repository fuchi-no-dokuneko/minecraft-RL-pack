import argparse,json,time
from pathlib import Path
import torch
from stable_baselines3 import DQN
from .vector import WorldFactory,WorldVectorEnv
from .vector_report import parameters,trained,loaded_actions
from .provenance import TaggedReplayBuffer
from .training_progress import TrainingProgress
from .settings import timeouts


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--worlds',nargs='+',default=['a','b'])
    parser.add_argument('--job-id',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--transitions',type=int)
    parser.add_argument('--smoke',action='store_true')
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[4]
    output=Path(args.output).resolve();output.mkdir(parents=True,exist_ok=False)
    worlds=[json.loads((root/f'02-minecraft-runtime/data/{n}/instance.json').read_text())['world_uuid'] for n in args.worlds]
    config=json.loads((root/'04-rl-toolkit/config/content-config/castle-training.json').read_text())
    total=config.pop('total_timesteps')
    if args.smoke:config.update(learning_starts=32,buffer_size=2048,batch_size=32)
    total=args.transitions or total
    if total<=config['learning_starts']:raise ValueError('Training must include a parameter update')
    (output/'config.json').write_text(json.dumps(dict(config,total_timesteps=total,worlds=worlds,job_id=args.job_id,deadlines=timeouts()),indent=2))
    torch.set_num_threads(1)
    env=WorldVectorEnv([WorldFactory(w,args.job_id) for w in worlds])
    try:
        model=DQN('MlpPolicy',env,replay_buffer_class=TaggedReplayBuffer,**config)
        before=parameters(model);started=time.monotonic()
        progress=TrainingProgress(output,args.job_id)
        try:model.learn(total,callback=progress)
        except BaseException:
            progress.finish('ABORTED');raise
        result=trained(model,before,worlds,args.job_id)
        result['training_seconds']=time.monotonic()-started
        model.save(output/'model')
        (output/'model.adapter.json').write_text(json.dumps(dict(algorithm='DQN')))
        loaded=DQN.load(output/'model',env=env)
        result['loaded_actions']=loaded_actions(model,loaded,env,100,output/'loaded-transitions.json')
        result['worker_pids']=[p.pid for p in env.processes]
        print(json.dumps(result),flush=True)
    except BaseException as error:
        (output/'result.json').write_text(json.dumps(dict(status='ABORTED',sampling='discard',reason=str(error))))
        raise
    finally:
        env.close()
    result['workers_stopped']=all(not p.is_alive() for p in env.processes)
    assert result['workers_stopped']
    (output/'result.json').write_text(json.dumps(result,indent=2))


if __name__=='__main__':main()
