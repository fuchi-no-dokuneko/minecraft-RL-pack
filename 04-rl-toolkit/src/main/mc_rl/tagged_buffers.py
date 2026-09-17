from copy import deepcopy
import numpy as np
from stable_baselines3.common.buffers import ReplayBuffer, RolloutBuffer


class TaggedReplayBuffer(ReplayBuffer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.provenance = np.empty((self.buffer_size, self.n_envs), dtype=object)

    def add(self, obs, next_obs, action, reward, done, infos):
        tags = [deepcopy(info['provenance']) for info in infos]
        position = self.pos
        super().add(obs, next_obs, action, reward, done, infos)
        self.provenance[position] = tags


class TaggedRolloutBuffer(RolloutBuffer):
    def reset(self):
        super().reset()
        self.provenance = np.empty((self.buffer_size, self.n_envs), dtype=object)
        self.pending_provenance = None

    def add(self, *args, **kwargs):
        tags = self.pending_provenance
        if tags is None or len(tags) != self.n_envs:
            raise RuntimeError('Missing rollout provenance; discard sample')
        position = self.pos
        super().add(*args, **kwargs)
        self.provenance[position] = deepcopy(tags)
        self.pending_provenance = None
