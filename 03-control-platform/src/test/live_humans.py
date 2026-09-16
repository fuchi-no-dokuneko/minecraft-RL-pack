import json
import time
from pathlib import Path
from mc_contracts.client import Client
from mc_contracts.heartbeat import Heartbeat

client = Client()
instance = json.loads(Path("02-minecraft-runtime/data/b/instance.json").read_text())
world = next(w for w in client.worlds() if w["world_uuid"] == instance["world_uuid"]
             and w["incarnation"] == instance["incarnation"] and w["connected"])
trace = []
env = client.call(world, "AcquireEnvironment", {"job_id": "human-prototype", "mode": "TRAINING"})["env_session_id"]
heartbeat = Heartbeat(world, env, [])


def call(operation, args=None):
    result = client.call(world, operation, args, env)
    trace.append(dict(operation=operation, args=args, result=result))
    assert result["code"] == "OK", result
    if "observation" in result:
        world.update(result["observation"])
    return result


try:
    call("Reset", {"scene": "gameplay", "seed": 11})
    humans = [a for a in world["actors"] if a["species"].startswith("human_")]
    assert len(humans) == 2
    assert all(a["simulation_updates"] == 0 for a in humans)
    positions = {a["actor_uuid"]: a["position"] for a in humans}
    time.sleep(2)
    call("Observe")
    assert all(a["simulation_updates"] == 0 for a in world["actors"] if a["species"].startswith("human_"))
    assert all(a["position"] == positions[a["actor_uuid"]] for a in world["actors"] if a["species"].startswith("human_"))
    call("SetConfig", {"mode": "SPRINT"})
    call("Step", dict(expected_tick=world["tick"], n_ticks=100, actions=[]))
    counts = {a["species"]:a["simulation_updates"] for a in world["actors"] if a["species"].startswith("human_")}
    assert counts == {"human_r":100, "human_s":100}, counts
    print("PLAYER_BASE_AND_QUOTA_PASS", counts)
finally:
    Path("fan-out/human-prototype.json").write_text(json.dumps(trace, indent=2))
    heartbeat.close()
    client.close()
