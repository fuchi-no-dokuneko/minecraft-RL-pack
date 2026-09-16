import numpy as np


def castle(actor):
    position = np.array(actor["position"])
    scale = np.array([32, 32, 32])
    return np.concatenate([(position - [-16, 64, -16]) / scale,
        actor["velocity"], (np.array([.5, 65, .5]) - position) / scale]).astype(np.float32)
