import json
import time
from .capacity_frames import environment,timing
from .capacity_sampler import Sampler
from .capacity_metadata import write


def worker(instance,config,path,barrier,clock):
    env=None
    with path.open('w') as output:
        def record(kind,**values):
            row=dict(kind=kind,at=time.perf_counter()-clock[0],**values)
            output.write(json.dumps(row)+'\n');output.flush()
        try:
            env=environment(instance,config)
            obs,_=env.reset(seed=config['seed']);env._call('SetConfig',dict(mode='SPRINT'))
            sampler=Sampler(env,config);sampler.reset(obs);write(env,instance,config,path,sampler)
            barrier.wait(timeout=180)
            warm=config['warmup_seconds'];end=clock[0]+warm+config['measurement_seconds']
            while time.perf_counter()<end:
                started=time.perf_counter();obs,reward,terminated,truncated,info=sampler.step()
                result=env.last_transition
                record('step',phase='measure' if started>=clock[0]+warm else 'warmup',
                    duration_ms=sampler.step_ms,cycle_ms=(time.perf_counter()-started)*1000,simulation_ms=result['simulation_ms'],
                    request_id=result['request_id'],episode_id=info['episode_id'],tick_start=info['tick_start'],
                    tick_end=info['tick_end'],actual_ticks=info['actual_ticks'],reward=reward,**timing(env),**sampler.timings)
                if terminated or truncated:
                    started=time.perf_counter();obs,_=env.reset(seed=config['seed']);sampler.reset(obs)
                    record('reset',duration_ms=(time.perf_counter()-started)*1000)
            return dict(world_uuid=instance['world_uuid'],elapsed=time.perf_counter()-clock[0],path=path,model=sampler.summary())
        except Exception as error:
            failure=repr(error);record('error',error=failure)
            barrier.abort()
            return dict(world_uuid=instance['world_uuid'],error=failure,path=path)
        finally:
            if env is not None:
                try:env.close()
                except Exception as error:record('cleanup_error',error=repr(error))
