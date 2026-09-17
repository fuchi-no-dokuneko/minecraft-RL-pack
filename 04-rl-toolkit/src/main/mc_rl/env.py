import gymnasium as gym
from .cleanup import connect
from .observations import castle, castle_space


class CastleEnv(gym.Env):
    def __init__(self, world_uuid, url="https://127.0.0.1:8443", job_id="gym"):
        connect(self,world_uuid,url,job_id)
        self.action_space = gym.spaces.Discrete(5)
        self.observation_space = castle_space()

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
        value = int(self.np_random.integers(0, 2**63-1)) if seed is None else seed
        self.reset_seed = value
        self._call("Reset", {"seed": value, "scene": "castle_smoke"})
        self.actor = self.world["actors"][0]["actor_uuid"]
        if not self.leases:
            lease = self._call("AcquireActor", {"actor_uuid": self.actor, "controller_id": "gym:"+self.job_id})
            self.actor_session = lease["actor_session_id"]
            self.leases.append(dict(actor_uuid=self.actor, actor_session_id=self.actor_session))
        return self.observation(), self.identity()

    def identity(self):
        return dict(job_id=self.job_id,**{k:self.world[k] for k in ['world_uuid','incarnation','episode_id']})

    def step(self, action):
        dx,dz = [(0,0),(0,-1),(0,1),(1,0),(-1,0)][int(action)]
        frame = dict(actor_uuid=self.actor, actor_session_id=self.actor_session,
                     move=dict(world_dx=dx, world_dz=dz))
        result = self._call("Step", dict(expected_tick=self.world["tick"], n_ticks=10, actions=[frame],
                            observation=getattr(self,"observation_spec",{})))
        self.last_transition = result
        result.update(self.identity())
        result["episode_seed"] = self.reset_seed
        info = {k:result[k] for k in ('tick_start','tick_end','actual_ticks','end_reason','reward_terms','new_cells','event_cursor')}
        info.update(self.identity())
        info['provenance']=dict(self.identity(),tick_start=result['tick_start'],tick_end=result['tick_end'])
        return self.observation(), result["reward"], result["terminated"], result["truncated"], info

    def close(self):
        from .cleanup import release
        release(self)

    def resume_episode(self,actor_uuid,actor_session_id,*,episode_id,seed=None):
        from .handoff import resume
        return resume(self,actor_uuid,actor_session_id,episode_id,seed)

    def handoff(self,controller_id):
        from .handoff import transfer
        return transfer(self,controller_id)
