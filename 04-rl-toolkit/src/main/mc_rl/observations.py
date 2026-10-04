import numpy as np
from gymnasium.spaces import Box


def castle_space():
    return Box(np.array([0]*3+[-np.inf]*3+[-1]*3, dtype=np.float32),
               np.array([1]*3+[np.inf]*3+[1]*3, dtype=np.float32))


def castle(actor,config=None):
    position = np.array(actor["position"])
    config=config or {}
    region=config.get('score_region',dict(xmin=-16,ymin=64,zmin=-16,xmax=16,ymax=96,zmax=16))
    target=config.get('target_region',dict(xmin=0,ymin=64,zmin=0,xmax=1,ymax=66,zmax=1))
    low=np.array([region[k+'min'] for k in 'xyz'])
    scale=np.array([region[k+'max'] for k in 'xyz'])-low
    center=np.array([(target[k+'min']+target[k+'max'])/2 for k in 'xyz'])
    return np.concatenate([(position-low)/scale,actor['velocity'],(center-position)/scale]).astype(np.float32)
