import json
from pathlib import Path
import numpy as np
from stable_baselines3.common.callbacks import BaseCallback
from .tagged_buffers import TaggedReplayBuffer, TaggedRolloutBuffer
from .transitions import collect_infos


class ProvenanceCallback(BaseCallback):
    def __init__(self, path=None, job_id="training"):
        super().__init__()
        self.path = Path(path) if path else None
        self.job_id = job_id

    def _on_step(self):
        infos = collect_infos(self.training_env, self.locals['infos'])
        buffer = getattr(self.model, 'rollout_buffer', None)
        if isinstance(buffer, TaggedRolloutBuffer):
            buffer.pending_provenance = [info['provenance'] for info in infos]
        rows = []
        for index, info in enumerate(infos):
            rows.append(dict(info['provenance'], seed=info['episode_seed'],
                action=np.asarray(self.locals["actions"][index]).tolist(),
                reward=float(self.locals["rewards"][index])))
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a") as stream:
                for row in rows:
                    stream.write(json.dumps(row) + "\n")
        return True
