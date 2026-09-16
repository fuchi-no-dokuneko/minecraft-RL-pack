import json
from pathlib import Path
from mc_rl.env import CastleEnv

wid = json.loads(Path("02-minecraft-runtime/data/b/instance.json").read_text())["world_uuid"]
env = CastleEnv(wid)
episodes = []
try:
    env._call("SetConfig", {"mode": "SPRINT"})
    for seed in range(101, 121):
        env.reset(seed=seed)
        trace = dict(seed=seed, world_uuid=wid, episode_id=env.world["episode_id"],
                     start=env.world["actors"][0]["position"], castle_blocks=env.world["castle_blocks"], steps=[])
        episodes.append(trace)
        assert 1900 <= trace["castle_blocks"] <= 2100
        for _ in range(200):
            x, _, z = env.world["actors"][0]["position"]
            action = 3 if x < 0 else 4 if x >= 1 else 2 if z < 0 else 1
            obs, reward, terminated, truncated, info = env.step(action)
            trace["steps"].append(dict(action=action, position=env.world["actors"][0]["position"], **info))
            if terminated or truncated:
                trace["end_reason"] = info["end_reason"]
                break
        assert trace.get("end_reason") == "SUCCESS", trace
    print("FOUR_START_SCRIPTED_ROUTES_PASS", len(episodes))
finally:
    Path("fan-out/castle-routes.json").write_text(json.dumps(episodes, indent=2))
    env.close()
