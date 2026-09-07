from .paths import ROOT
import yaml
from .env_spaces import ACTIONS

FIELDS=['x','y','z','health','ammo','durability','resources','mature']

def load():
    scene=yaml.safe_load((ROOT/'server/config/content-config/scenario.yaml').read_text())
    config=scene['training']
    if config['actions']!=ACTIONS or config['observation_fields']!=FIELDS:
        raise ValueError('UNSUPPORTED_TRAINING_LAYOUT')
    slots=config['slots']
    if len({s['slot'] for s in slots})!=len(slots):raise ValueError('DUPLICATE_AGENT_SLOT')
    return config

def completed(task,actors):
    goal=task.get('success')
    if not goal:return False
    actor=actors.get(goal['actor_id'])
    return bool(actor and actor[goal['axis']]<=goal['maximum'])
