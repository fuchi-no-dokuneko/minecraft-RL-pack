from pettingzoo import ParallelEnv
from gymnasium import spaces
from .rpc import Client
from .env_spaces import OBSERVATION,observe,action

class MinecraftEnv(ParallelEnv):
    metadata={'name':'minecraft_rl_v0','render_modes':[]}
    def __init__(self,instance='a',max_cycles=100,reset_mode='cold',task=None):
        if reset_mode not in ('cold','soft'):raise ValueError('INVALID_RESET_MODE')
        self.instance=instance;self.reset_mode=reset_mode
        self.client=Client(instance);self.max_cycles=max_cycles
        from .training_config import load
        self.training=load();self.task=self.training['task'] if task is None else task
        self.possible_agents=[s['slot'] for s in self.training['slots']]
        self.agents=[];self.mapping={};self.leases={};self.sequences={}
        self.action_spaces={a:spaces.Discrete(len(self.training['actions'])) for a in self.possible_agents}
        self.observation_spaces={a:OBSERVATION for a in self.possible_agents}
    def observation_space(self,a):return self.observation_spaces[a]
    def action_space(self,a):return self.action_spaces[a]
    def reset(self,seed=None,options=None):
        if self.reset_mode=='cold':
            from .reset import reset
            self.client.close();reset(self.instance);self.client=Client(self.instance)
        reserved=sum(s['actor_id'] is None for s in self.training['slots'])
        r=self.client.call('InitScenario',data={'seed':712367 if seed is None else seed,'agent_slots':reserved})
        if not r['ok']:raise RuntimeError(r)
        self.snapshot=r;self.cycles=0
        self.mapping={s['slot']:s['actor_id'] for s in self.training['slots'] if s['actor_id']}
        self.agents=list(self.mapping);self.leases={};self.sequences={}
        for slot,actor in self.mapping.items():
            q=self.client.call('AcquireControl',actor_id=actor,controller='RL')
            self.leases[slot]=q['data']['lease'];self.sequences[slot]=0
        return self._obs(),{a:{} for a in self.agents}
    def _actors(self):return {a['actor_id']:a for a in self.snapshot['data']['actors']}
    def _obs(self):return {a:observe(self._actors().get(self.mapping[a]),self.snapshot['tick'],self._actors()) for a in self.agents}
    def step(self,actions):
        from .env_step import advance
        return advance(self,actions)
    def close(self):self.client.close()
