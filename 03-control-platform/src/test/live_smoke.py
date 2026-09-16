"""Run against a freshly started real world; save inputs and actual results."""
import json
from pathlib import Path
import time
from mc_contracts.client import Client


client = Client()
instance = json.loads(Path("02-minecraft-runtime/data/a/instance.json").read_text())
world = next(w for w in client.worlds() if w["world_uuid"] == instance["world_uuid"] and w["connected"])
trace = []
env = ""


def call(operation, args=None, request_id=None):
    result = client.call(world, operation, args, env, request_id)
    trace.append(dict(operation=operation, args=args, result=result))
    if "observation" in result:
        world.update(result["observation"])
    return result


try:
    env = call("AcquireEnvironment", {"job_id": "live-smoke", "mode": "TRAINING"})["env_session_id"]
    actor = world["actors"][0]["actor_uuid"]
    lease = call("AcquireActor", {"actor_uuid": actor, "controller_id": "smoke"})["actor_session_id"]
    before = world["tick"]
    for _ in range(5):
        time.sleep(1)
        assert call("Heartbeat", {"actors": [dict(actor_uuid=actor, actor_session_id=lease)]})["code"] == "OK"
    assert call("Observe")["observation"]["tick"] == before
    position = world["actors"][0]["position"]
    for count in [1, 10, 100]:
        frame = dict(actor_uuid=actor, actor_session_id=lease, move=dict(world_dx=1, world_dz=0))
        result = call("Step", dict(expected_tick=world["tick"], n_ticks=count, actions=[frame]))
        assert result["code"] == "OK", result
        assert result["actual_ticks"] == count, result
    assert world["actors"][0]["position"] != position, "movement had no effect"
    # Renew ownership before the next batch; long Step can consume the lease interval.
    repeat = call("Observe", request_id="observe-retry")
    assert call("Observe", request_id="observe-retry") == repeat
    conflict = call("AcquireActor", {"actor_uuid": actor, "controller_id": "competitor"})
    assert conflict["code"] == "CONTROL_CONFLICT"
    print("LIVE_SMOKE_PASS", world["tick"], world["actors"][0]["position"])
finally:
    Path("fan-out/live-control.json").write_text(json.dumps(trace, indent=2))
    client.close()
