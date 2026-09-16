import argparse
import json
from .env import CastleEnv


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("world_uuid")
    parser.add_argument("--steps", type=int, default=10)
    args = parser.parse_args()
    env = CastleEnv(args.world_uuid)
    try:
        env.reset(seed=11)
        env.action_space.seed(11)
        for _ in range(args.steps):
            _, reward, terminated, truncated, info = env.step(env.action_space.sample())
            print(json.dumps(dict(tick=info["tick_end"], reward=reward,
                                  terminated=terminated, truncated=truncated)))
            if terminated or truncated:
                env.reset(seed=11)
    finally:
        env.close()


if __name__ == "__main__":
    main()
