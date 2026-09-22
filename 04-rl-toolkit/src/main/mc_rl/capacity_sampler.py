import time
from .transitions import collect_step
from .capacity_learning import Learner


class Sampler:
    def __init__(self,env,config):
        self.env=env;self.config=config;self.model=None;self.observation=None;self.timings={}
        if config['model']=='dqn':
            self.model=Learner(env,config)

    def reset(self,observation):self.observation=observation

    def step(self):
        started=time.perf_counter()
        action=self.config['action'] if self.model is None else int(self.model.model.predict(self.observation,deterministic=True)[0])
        inference=(time.perf_counter()-started)*1000
        started=time.perf_counter();result=collect_step(self.env,action);self.step_ms=(time.perf_counter()-started)*1000
        obs,reward,terminated,truncated,info=result
        ticks=info['actual_ticks'];quota=self.config['step_ticks']
        if not self.env.observation_space.contains(obs) or not (0<ticks<=quota and (ticks==quota or terminated or truncated)):
            raise RuntimeError('Invalid observation or quota; transition discarded')
        values=dict(replay_ms=0,learning_ms=0)
        if self.model is not None:
            tag=info['provenance']
            if tag['world_uuid']!=self.env.world['world_uuid']:raise RuntimeError('Wrong replay world')
            values=self.model.add(self.observation,obs,action,reward,terminated,truncated,info)
        self.observation=obs
        self.timings=dict(inference_ms=inference,**values)
        return result

    def summary(self):
        if self.model is None:return dict(model='none',replay_entries=0)
        return self.model.summary()
