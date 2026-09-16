from typing import Protocol


class ModelAdapter(Protocol):
    def predict(self, observation): ...
    def learn(self, transitions: int): ...
    def save(self, path): ...


class SB3Adapter:
    def __init__(self, algorithm, env, **kwargs):
        # This import belongs only to the optional learning installation.
        from stable_baselines3 import DQN, PPO
        if algorithm == "DQN":
            from .provenance import TaggedReplayBuffer
            kwargs.setdefault("replay_buffer_class", TaggedReplayBuffer)
        self.model = {"DQN": DQN, "PPO": PPO}[algorithm]("MlpPolicy", env, **kwargs)

    def predict(self, observation):
        return self.model.predict(observation, deterministic=True)[0]

    def learn(self, transitions):
        from .provenance import ProvenanceCallback
        self.model.learn(total_timesteps=transitions, callback=ProvenanceCallback())

    def save(self, path):
        self.model.save(path)

    @classmethod
    def load(cls, algorithm, path, env):
        from stable_baselines3 import DQN, PPO
        instance = cls.__new__(cls)
        instance.model = {"DQN": DQN, "PPO": PPO}[algorithm].load(path, env=env)
        return instance
