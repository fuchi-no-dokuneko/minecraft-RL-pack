import gymnasium as gym
import numpy as np
from mc_contracts.client import Client
from mc_contracts.heartbeat import Heartbeat
from .observations import castle


class CastleEnv(gym.Env):
    metadata = {"render_modes": []}
    def __init__(self, world_uuid, url="https://127.0.0.1:8443"):
        self.client = Client(url)
        self.world = next(w for w in self.client.worlds() if w["world_uuid"] == world_uuid)
        self.session = self._call("AcquireEnvironment", {"job_id": "gym", "mode": "TRAINING"})["env_session_id"]
        self.leases = []
        self.heartbeat = Heartbeat(self.world, self.session, self.leases, url)
        self.action_space = gym.spaces.Discrete(5)
        self.observation_space = gym.spaces.Box(
            np.array([0]*3+[-np.inf]*3+[-1]*3, dtype=np.float32),
            np.array([1]*3+[np.inf]*3+[1]*3, dtype=np.float32))

    def _call(self, method, args=None):
        result = self.client.call(self.world, method, args, getattr(self, "session", ""))
        if result["code"] != "OK":
            raise RuntimeError(f"discard transition: {result}")
        if "observation" in result:
            self.world.update(result["observation"])
        return result

    def observation(self):
        actor = next(a for a in self.world["actors"] if a["actor_uuid"] == self.actor)
        return castle(actor)

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self._call("Reset", {"seed": 11 if seed is None else seed, "scene": "castle_smoke"})
        self.actor = self.world["actors"][0]["actor_uuid"]
        if not self.leases:
            lease = self._call("AcquireActor", {"actor_uuid": self.actor, "controller_id": "gym"})
            self.actor_session = lease["actor_session_id"]
            self.leases.append(dict(actor_uuid=self.actor, actor_session_id=self.actor_session))
        return self.observation(), dict(world_uuid=self.world["world_uuid"], episode_id=self.world["episode_id"])

    def step(self, action):
        dx,dz = [(0,0),(0,-1),(0,1),(1,0),(-1,0)][int(action)]
        frame = dict(actor_uuid=self.actor, actor_session_id=self.actor_session,
                     move=dict(world_dx=dx, world_dz=dz))
        result = self._call("Step", dict(expected_tick=self.world["tick"], n_ticks=10, actions=[frame],
                            observation=getattr(self,"observation_spec",{})))
        self.last_transition = result
        info = {key:result[key] for key in ("world_uuid", "tick_start", "tick_end",
                 "actual_ticks", "end_reason", "reward_terms", "new_cells")}
        return self.observation(), result["reward"], result["terminated"], result["truncated"], info

    def close(self):
        self.heartbeat.close()
        if self.leases:
            self._call("ReleaseActor", dict(self.leases[0], next_mode="EXTERNAL_WAIT"))
        self._call("ReleaseEnvironment", {"mode": "FROZEN"})
        self.client.close()
