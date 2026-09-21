import base64
import gymnasium as gym
import numpy as np
from .env import CastleEnv


class RgbEnv(CastleEnv):
    def __init__(self,world_uuid,url="https://127.0.0.1:8443",camera_id="train",resource_pack_id="vanilla",job_id="gym"):
        self.image=None
        self.observation_spec=dict(rgb=True,camera_id=camera_id,mode="first_person",resource_pack_id=resource_pack_id)
        super().__init__(world_uuid,url,job_id)
        self.observation_space=gym.spaces.Box(0,255,shape=(256,256,3),dtype=np.uint8)

    def _call(self,method,args=None,request_id=None):
        rgb=bool((args or {}).get('observation',{}).get('rgb'))
        if rgb:self.image=None;self.frame_info=None
        result=super()._call(method,args,request_id)
        if rgb and 'frame' not in result:
            raise RuntimeError('discard transition: missing frame')
        if "frame" in result:
            frame=result["frame"]
            observation=result["observation"]
            for key in ("world_uuid","incarnation","episode_id","tick","snapshot_id"):
                if frame[key]!=observation[key]:
                    raise RuntimeError("discard transition: frame identity mismatch")
            applied=frame.get('render_state_applied',{})
            for key,value in observation['render_state'].items():
                actual=applied.get(key)
                equal=actual==value if key in ('world_time','time_of_day') else actual is not None and abs(actual-value)<1e-6
                if not equal:raise RuntimeError('discard transition: render state mismatch')
            pixels=np.frombuffer(base64.b64decode(frame["rgb"],validate=True),dtype=np.uint8)
            self.image=pixels.reshape(256,256,3).copy()
            self.frame_info={k:v for k,v in frame.items() if k!="rgb"}
        return result

    def reset(self,*,seed=None,options=None):
        self.image=None
        _,info=super().reset(seed=seed,options=options)
        return self.synchronize(),info

    def synchronize(self):
        self.observation_spec["actor_uuid"]=self.actor
        self._call("SetCamera",{k:v for k,v in self.observation_spec.items() if k!='rgb'})
        self._call("Observe",{"observation":self.observation_spec})
        return self.observation()

    def observation(self):
        return self.image
