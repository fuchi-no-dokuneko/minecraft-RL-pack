from copy import deepcopy
import gymnasium as gym
import numpy as np
from mc_contracts.task import TaskDefinition
from .env import CastleEnv
from .actor_observations import actor_vector
from .calls import available
from .steps import advance


class ActorEnv(CastleEnv):
    def __init__(self,world_uuid,task_definition,url='https://127.0.0.1:8443',job_id='actor-gym'):
        self.task=TaskDefinition.model_validate(task_definition)
        self.plan=self.task.environment
        if self.plan is None:raise ValueError('Task environment definition required')
        super().__init__(world_uuid,url,job_id)
        self.action_space=gym.spaces.Discrete(len(self.plan.actions))
        self.observation_space=gym.spaces.Box(-np.inf,np.inf,
            shape=(len(self.plan.observation_fields),),dtype=np.float32)

    def observation(self):
        actor=next(a for a in self.world['actors'] if a['actor_uuid']==self.actor)
        return actor_vector(actor,self.plan.observation_fields)

    def reset(self,*,seed=None,options=None):
        available(self);gym.Env.reset(self,seed=seed)
        chosen=deepcopy(getattr(self,'reset_options',{}) if options is None else options)
        if not set(chosen)<={'config','actors'}:raise ValueError('Reset accepts config and actors')
        if 'actors' in chosen and not any(a['species']==self.plan.actor_kind for a in chosen['actors']):
            raise ValueError('Controlled actor kind missing from reset actors')
        value=int(self.np_random.integers(0,2**63-1)) if seed is None else seed
        self._call('Reset',dict(seed=value,scene=self.plan.scene,
            task_definition=self.task.model_dump(mode='json',exclude_none=True),**chosen))
        self.reset_seed,self.reset_options=value,chosen
        actor=next(a for a in self.world['actors'] if a['species']==self.plan.actor_kind)
        self.actor=actor['actor_uuid']
        present={a['actor_uuid'] for a in self.world['actors']}
        self.leases[:]=[a for a in self.leases if a['actor_uuid'] in present]
        lease=next((a for a in self.leases if a['actor_uuid']==self.actor),None)
        if lease is None:
            lease=dict(actor_uuid=self.actor,actor_session_id=self._call('AcquireActor',
                dict(actor_uuid=self.actor,controller_id='gym:'+self.job_id))['actor_session_id'])
            self.leases.append(lease)
        self.actor_session=lease['actor_session_id']
        return self.observation(),self.identity()

    def step(self,action):
        self.last_transition=None
        if not self.action_space.contains(action):raise ValueError('Action outside declared space')
        frame=self.plan.actions[int(action)].model_dump(mode='json',exclude_none=True)
        frame.update(actor_uuid=self.actor,actor_session_id=self.actor_session)
        return advance(self,frame,self.plan.step_ticks)
