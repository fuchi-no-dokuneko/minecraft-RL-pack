import json
from pathlib import Path
from semantic_checker import check_env
from stable_baselines3.common.env_checker import check_env as sb3_check
from mc_rl.env import CastleEnv

world = json.loads(Path("02-minecraft-runtime/data/b/instance.json").read_text())["world_uuid"]
env = CastleEnv(world)
trace = Path("fan-out/gym-transitions.jsonl").open("w")
try:
    env._call("SetConfig", {"mode": "SPRINT"})
    check_env(env, skip_render_check=True)
    sb3_check(env)
    observation, _ = env.reset(seed=11)
    env.action_space.seed(11)
    for i in range(1000):
        observation, reward, terminated, truncated, info = env.step(env.action_space.sample())
        assert env.observation_space.contains(observation)
        raw = env.last_transition
        assert info['episode_id']==raw['observation']['episode_id']
        trace.write(json.dumps(dict(world_uuid=raw["world_uuid"],
            episode_id=raw["observation"]["episode_id"], tick=raw["tick_end"],
            observation=observation.tolist(), reward=reward,
            terminated=terminated, truncated=truncated)) + "\n")
        if terminated or truncated:
            env.reset(seed=11+i)
    print("GYM_CHECK_AND_1000_REAL_STEPS_PASS")
finally:
    trace.close()
    env.close()
