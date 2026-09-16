import base64
import gymnasium as gym
import numpy as np
from .env import CastleEnv


class RgbEnv(CastleEnv):
    def __init__(self,world_uuid,url="https://127.0.0.1:8443",camera_id="train",resource_pack_id="vanilla"):
        self.image=None
        self.observation_spec=dict(rgb=True,camera_id=camera_id,mode="first_person",resource_pack_id=resource_pack_id)
        super().__init__(world_uuid,url)
        self.observation_space=gym.spaces.Box(0,255,shape=(256,256,3),dtype=np.uint8)

    def _call(self,method,args=None):
        result=super()._call(method,args)
        if "frame" in result:
            frame=result["frame"]
            observation=result["observation"]
            for key in ("world_uuid","incarnation","episode_id","tick","snapshot_id"):
                if frame[key]!=observation[key]:
                    raise RuntimeError("discard transition: frame identity mismatch")
            pixels=np.frombuffer(base64.b64decode(frame["rgb"],validate=True),dtype=np.uint8)
            self.image=pixels.reshape(256,256,3).copy()
            self.frame_info={k:v for k,v in frame.items() if k!="rgb"}
        return result

    def reset(self,*,seed=None,options=None):
        self.image=None
        _,info=super().reset(seed=seed,options=options)
        self.observation_spec["actor_uuid"]=self.actor
        self._call("SetCamera",{k:v for k,v in self.observation_spec.items() if k!='rgb'})
        self._call("Observe",{"observation":self.observation_spec})
        return self.observation(),info

    def observation(self):
        return self.image
