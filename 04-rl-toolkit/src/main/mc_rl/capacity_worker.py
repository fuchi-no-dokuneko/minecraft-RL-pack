import json
import time
from .capacity_frames import environment,timing
from .transitions import collect_step


def worker(instance,config,path,barrier,clock):
    env=None
    with path.open('w') as output:
        def record(kind,**values):
            row=dict(kind=kind,at=time.perf_counter()-clock[0],**values)
            output.write(json.dumps(row)+'\n');output.flush()
        try:
            env=environment(instance,config)
            env.reset(seed=config['seed']);env._call('SetConfig',dict(mode='SPRINT'))
            if instance['name']=='a' and config['observation']=='structured':
                env._call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=env.actor,
                    pose=dict(x=.5,y=68.5,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)))
            metadata=dict(instance=instance,world=env.world,configuration=config)
            if config['observation']=='rgb':metadata['rendered_frame']=env.frame_info
            path.with_suffix('.metadata.json').write_text(json.dumps(metadata,indent=2))
            barrier.wait(timeout=180)
            warm=config['warmup_seconds'];end=clock[0]+warm+config['measurement_seconds']
            while time.perf_counter()<end:
                started=time.perf_counter();obs,reward,terminated,truncated,info=collect_step(env,config['action'])
                result=env.last_transition
                if not env.observation_space.contains(obs) or info['actual_ticks']!=config['step_ticks']:
                    raise RuntimeError('Invalid observation or step quota; transition discarded')
                record('step',phase='measure' if started>=clock[0]+warm else 'warmup',
                    duration_ms=(time.perf_counter()-started)*1000,simulation_ms=result['simulation_ms'],
                    request_id=result['request_id'],episode_id=info['episode_id'],tick_start=info['tick_start'],
                    tick_end=info['tick_end'],actual_ticks=info['actual_ticks'],reward=reward,**timing(env))
                if terminated or truncated:
                    started=time.perf_counter();env.reset(seed=config['seed'])
                    record('reset',duration_ms=(time.perf_counter()-started)*1000)
            return dict(world_uuid=instance['world_uuid'],elapsed=time.perf_counter()-clock[0],path=path)
        except Exception as error:
            failure=repr(error);record('error',error=failure)
            barrier.abort()
            return dict(world_uuid=instance['world_uuid'],error=failure,path=path)
        finally:
            if env is not None:
                try:env.close()
                except Exception as error:record('cleanup_error',error=repr(error))
