import json
import time
from pathlib import Path
from uuid import uuid4
from mc_contracts.client import Client
from mc_contracts.heartbeat import Heartbeat


class LiveWorld:
    def __init__(self, name, evidence):
        self.client, self.trace, self.leases = Client(), [], []
        self.path = Path(f"fan-out/{evidence}.json")
        instance = json.loads(Path(f"02-minecraft-runtime/data/{name}/instance.json").read_text())
        deadline = time.monotonic() + 60
        while True:
            candidates = [w for w in self.client.worlds() if w["world_uuid"] == instance["world_uuid"]
                          and w["incarnation"] == instance["incarnation"] and w["connected"] and w["ready"]]
            if candidates:
                self.world = candidates[0]
                break
            if time.monotonic() >= deadline:
                raise TimeoutError("World did not become READY")
            time.sleep(.25)
        self.env = self.client.call(self.world, "AcquireEnvironment", {"job_id": evidence, "mode": "TRAINING"})["env_session_id"]
        self.heartbeat = Heartbeat(self.world, self.env, self.leases)

    def call(self, op, args=None, code="OK", request_id=None):
        request_id = request_id or str(uuid4())
        result = self.client.call(self.world, op, args, self.env, request_id)
        self.trace.append(dict(operation=op, args=args, request_id=request_id, result=result))
        self.path.write_text(json.dumps(self.trace, indent=2))
        assert result["code"] == code, result
        if "observation" in result:
            self.world.update(result["observation"])
        return result

    def actor(self, species="witch_r"):
        return next(a for a in self.world["actors"] if a["species"] == species)

    def acquire(self, species="witch_r"):
        actor = self.actor(species)
        result = self.call("AcquireActor", dict(actor_uuid=actor["actor_uuid"], controller_id="uat"))
        frame = dict(actor_uuid=actor["actor_uuid"], actor_session_id=result["actor_session_id"])
        self.leases.append(frame)
        return frame

    def step(self, ticks, frames=None, **kwargs):
        return self.call("Step", dict(expected_tick=self.world["tick"], n_ticks=ticks, actions=frames or []), **kwargs)

    def close(self):
        self.heartbeat.close()
        for lease in self.leases:
            self.call("ReleaseActor", dict(lease, next_mode="EXTERNAL_WAIT"))
        self.call("ReleaseEnvironment", {"mode": "FROZEN"})
        self.client.close()
