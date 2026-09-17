from typing import Protocol
import json
from pathlib import Path


class ModelAdapter(Protocol):
    def predict(self, observation): ...
    def learn(self, transitions: int): ...
    def save(self, path): ...
    @classmethod
    def load(cls, path, env): ...


class SB3Adapter:
    def __init__(self, algorithm, env, **kwargs):
        self.algorithm = algorithm
        # This import belongs only to the optional learning installation.
        from stable_baselines3 import DQN, PPO
        if algorithm == "DQN":
            from .provenance import TaggedReplayBuffer
            kwargs.setdefault("replay_buffer_class", TaggedReplayBuffer)
        else:
            from .tagged_buffers import TaggedRolloutBuffer
            kwargs.setdefault("rollout_buffer_class", TaggedRolloutBuffer)
        self.model = {"DQN": DQN, "PPO": PPO}[algorithm]("MlpPolicy", env, **kwargs)

    def predict(self, observation):
        return self.model.predict(observation, deterministic=True)[0]

    def learn(self, transitions):
        from .provenance import ProvenanceCallback
        self.model.learn(total_timesteps=transitions, callback=ProvenanceCallback())

    def save(self, path):
        self.model.save(path)
        Path(str(path)+".adapter.json").write_text(json.dumps({"algorithm":self.algorithm}))

    @classmethod
    def load(cls, path, env):
        from stable_baselines3 import DQN, PPO
        algorithm = json.loads(Path(str(path)+".adapter.json").read_text())["algorithm"]
        instance = cls.__new__(cls)
        instance.algorithm = algorithm
        from .tagged_buffers import TaggedReplayBuffer, TaggedRolloutBuffer
        buffers = dict(replay_buffer_class=TaggedReplayBuffer) if algorithm == 'DQN' else dict(rollout_buffer_class=TaggedRolloutBuffer)
        instance.model = {"DQN": DQN, "PPO": PPO}[algorithm].load(path, env=env, **buffers)
        return instance
