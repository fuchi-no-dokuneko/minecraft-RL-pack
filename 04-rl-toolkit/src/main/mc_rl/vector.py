from dataclasses import dataclass
import time
from stable_baselines3.common.vec_env import SubprocVecEnv
from .env import CastleEnv
from .settings import timeouts


@dataclass(frozen=True)
class WorldFactory:
    world_uuid: str
    job_id: str
    url: str = 'https://127.0.0.1:8443'

    def __call__(self):
        import torch
        torch.set_num_threads(1)
        env=CastleEnv(self.world_uuid,self.url,self.job_id)
        try:
            env._call('SetConfig',dict(mode='SPRINT'))
            return env
        except BaseException:
            env.close()
            raise


class WorldVectorEnv(SubprocVecEnv):
    """One job's batch waits for its native worlds; other jobs are independent."""
    def __init__(self, factories, batch_timeout=None):
        worlds=[f.world_uuid for f in factories]
        if not worlds or len(worlds)!=len(set(worlds)):
            raise ValueError('Each vector worker needs a different native world')
        self.batch_timeout=batch_timeout or timeouts()['vector_batch_timeout_ms']/1000
        try:
            super().__init__(factories,start_method='spawn')
        except BaseException:
            self.close()
            raise

    def step_wait(self):
        deadline=time.monotonic()+self.batch_timeout
        try:
            for remote in self.remotes:
                if not remote.poll(max(0,deadline-time.monotonic())):
                    raise TimeoutError('discard vector batch: worker deadline')
            from .transitions import collect_infos
            observation,rewards,dones,infos=super().step_wait()
            return observation,rewards,dones,collect_infos(self,infos)
        except (EOFError,BrokenPipeError,ConnectionError,TimeoutError):
            self.waiting=False
            raise

    def close(self):
        if getattr(self,'closed',False):return
        for remote in getattr(self,'remotes',[]):
            try:remote.send(('close',None))
            except (OSError,EOFError):pass
        deadline=time.monotonic()+12
        for process in getattr(self,'processes',[]):
            process.join(max(0,deadline-time.monotonic()))
            if process.is_alive():process.terminate();process.join(2)
            if process.is_alive():process.kill();process.join(2)
        for remote in getattr(self,'remotes',[]):remote.close()
        self.waiting=False
        self.closed=True
