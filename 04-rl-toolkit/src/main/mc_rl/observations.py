import numpy as np
from gymnasium.spaces import Box


def castle_space():
    return Box(np.array([0]*3+[-np.inf]*3+[-1]*3, dtype=np.float32),
               np.array([1]*3+[np.inf]*3+[1]*3, dtype=np.float32))


def castle(actor):
    position = np.array(actor["position"])
    scale = np.array([32, 32, 32])
    return np.concatenate([(position - [-16, 64, -16]) / scale,
        actor["velocity"], (np.array([.5, 65, .5]) - position) / scale]).astype(np.float32)
