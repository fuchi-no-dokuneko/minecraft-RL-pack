import gymnasium as gym
from .parallel_env import MinecraftEnv

class SingleActorEnv(gym.Env):
    metadata={'render_modes':[]}
    def __init__(self,instance='a',reset_mode='cold'):
        self.env=MinecraftEnv(instance,reset_mode=reset_mode)
        self.observation_space=self.env.observation_space('human')
        self.action_space=self.env.action_space('human')
    def reset(self,seed=None,options=None):
        super().reset(seed=seed)
        obs,infos=self.env.reset(seed=seed,options=options)
        return obs['human'],infos['human']
    def step(self,action):
        obs,reward,terminated,truncated,info=self.env.step({'human':action,'advanced':0})
        return obs['human'],reward['human'],terminated['human'],truncated['human'],info['human']
    def close(self):self.env.close()
