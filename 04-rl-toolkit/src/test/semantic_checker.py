"""Gym determinism compares game facts; episode UUID renewal is checked apart."""
import json
from pathlib import Path
from uuid import UUID
import gymnasium as gym
from gymnasium.utils.env_checker import check_env as gym_check


class EpisodeFacts(gym.Wrapper):
    def __init__(self,env):
        super().__init__(env);self.episodes=[];self.steps=[]

    def reset(self,**kwargs):
        observation,info=self.env.reset(**kwargs)
        identity=info['episode_id'];UUID(identity)
        assert identity==self.env.world['episode_id']
        assert identity not in self.episodes,'Reset reused an episode identity'
        self.episodes.append(identity)
        return observation,info

    def step(self,action):
        observation,reward,terminated,truncated,info=self.env.step(action)
        identity=info['episode_id']
        assert identity==self.env.world['episode_id']==self.episodes[-1]
        raw=self.env.last_transition
        assert identity==raw['observation']['episode_id']
        for key in ['world_uuid','incarnation','tick_end']:
            assert info[key]==raw[key]
        self.steps.append(dict(episode_id=identity,tick=info['tick_end']))
        facts=dict(info);facts.pop('episode_id')
        return observation,reward,terminated,truncated,facts


def check_env(env,**kwargs):
    view=EpisodeFacts(env);report=dict(projected_info_fields=['episode_id'],
        scope='Gym checks all game facts; real UUID uniqueness and step identity are separately asserted.')
    try:
        gym_check(view,**kwargs)
        report['status']='PASS'
    except Exception as error:report.update(status='FAIL',error=repr(error));raise
    finally:
        report.update(episodes=view.episodes,steps=view.steps)
        name=''.join(c if c.isalnum() or c in '-_' else '_' for c in env.job_id)
        Path('fan-out/gym-semantic-'+name+'.json').write_text(json.dumps(report,indent=2))
