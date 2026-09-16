import json
from pathlib import Path
import numpy as np


def evaluate(env, predict, path):
    episodes = []
    for seed in range(101, 121):
        observation, _ = env.reset(seed=seed)
        rng = np.random.default_rng(seed)
        row = dict(seed=seed, world_uuid=env.world["world_uuid"],
                   episode_id=env.world["episode_id"], actions=[], reward=0)
        for _ in range(200):
            action = int(rng.integers(5) if predict is None else predict(observation))
            observation, reward, terminated, truncated, info = env.step(action)
            row["actions"].append(action)
            row["reward"] += reward
            if terminated or truncated:
                row.update(end_reason=info["end_reason"], tick=info["tick_end"])
                break
        episodes.append(row)
        Path(path).write_text(json.dumps(episodes, indent=2))
        print("evaluation", Path(path).stem, seed, row.get("end_reason"), flush=True)
    return sum(row.get("end_reason") == "SUCCESS" for row in episodes)
