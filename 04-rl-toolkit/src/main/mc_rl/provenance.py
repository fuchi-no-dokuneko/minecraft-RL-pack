import json
from pathlib import Path
import numpy as np
from stable_baselines3.common.buffers import ReplayBuffer
from stable_baselines3.common.callbacks import BaseCallback


class TaggedReplayBuffer(ReplayBuffer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.provenance = np.empty((self.buffer_size, self.n_envs), dtype=object)

    def add(self, obs, next_obs, action, reward, done, infos):
        self.provenance[self.pos] = [info["provenance"] for info in infos]
        super().add(obs, next_obs, action, reward, done, infos)


class ProvenanceCallback(BaseCallback):
    def __init__(self, path=None, job_id="training"):
        super().__init__()
        self.path = Path(path) if path else None
        self.job_id = job_id

    def _on_step(self):
        transitions = self.training_env.get_attr("last_transition")
        rows = []
        for info, raw in zip(self.locals["infos"], transitions, strict=True):
            identity = dict(job_id=self.job_id, world_uuid=raw["world_uuid"],
                episode_id=raw["observation"]["episode_id"],
                tick_start=raw["tick_start"], tick_end=raw["tick_end"])
            info["provenance"] = identity
            rows.append(identity)
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a") as stream:
                for row in rows:
                    stream.write(json.dumps(row) + "\n")
        return True
