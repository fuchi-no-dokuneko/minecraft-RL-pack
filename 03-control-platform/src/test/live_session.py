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
        self.path.with_suffix('.jsonl').write_text('')
        instance = json.loads(Path(f"02-minecraft-runtime/data/{name}/instance.json").read_text())
        self.world = self.client.wait_world(instance["world_uuid"],instance["incarnation"],timeout=180)
        acquired = self.client.call(self.world, "AcquireEnvironment", {"job_id": evidence, "mode": "TRAINING"})
        assert acquired['code']=='OK',acquired
        self.env = acquired["env_session_id"]
        self.world.update(acquired["observation"])
        self.heartbeat = Heartbeat(self.world, self.env, self.leases)

    def call(self, op, args=None, code="OK", request_id=None):
        request_id = request_id or str(uuid4())
        result = self.client.call(self.world, op, args, self.env, request_id)
        if result['code']==code and 'observation' in result:
            self.world.update(result['observation'])
        self.trace.append(dict(operation=op, args=args, request_id=request_id, result=result,
                               heartbeat_error=self.heartbeat.error))
        with self.path.with_suffix('.jsonl').open('a') as stream:
            stream.write(json.dumps(self.trace[-1])+'\n')
        assert result["code"] == code, result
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

    def release_actors(self):
        self.heartbeat.close()
        try:
            for lease in self.leases:
                self.call("ReleaseActor", dict(lease, next_mode="EXTERNAL_WAIT"))
            self.leases.clear()
        finally:
            self.heartbeat = Heartbeat(self.world, self.env, self.leases)

    def close(self):
        self.heartbeat.close()
        try:
            for lease in self.leases:
                self.call("ReleaseActor", dict(lease, next_mode="EXTERNAL_WAIT"))
            self.call("ReleaseEnvironment", {"mode": "FROZEN"})
        finally:
            self.client.close()
            if self.trace:self.path.write_text(json.dumps(self.trace,indent=2))
