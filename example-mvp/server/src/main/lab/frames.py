"""Validate frames captured by the native Fabric and CraftGround adapters."""
from dataclasses import dataclass
import numpy as np

@dataclass
class FrameGate:
    episode_id:str
    actor_id:str
    server_tick:int
    resource_hash:str
    last_frame_id:int=-1
    loaded_at_ns:int=0

    def accept(self,rgb,metadata):
        expected={'episode_id':self.episode_id,'actor_id':self.actor_id,
          'server_tick':self.server_tick,'resource_hash':self.resource_hash}
        for key,value in expected.items():
            if metadata.get(key)!=value:
                raise ValueError('FRAME_MISMATCH:'+key)
        if not metadata.get('ready'):
            raise ValueError('FRAME_NOT_READY')
        if metadata.get('frame_id',-1)<=self.last_frame_id:
            raise ValueError('STALE_FRAME')
        if not self.loaded_at_ns or metadata.get('captured_at_ns',0)<=self.loaded_at_ns:
            raise ValueError('RESOURCE_NOT_READY')
        if rgb.shape!=(128,128,3) or rgb.dtype!=np.uint8:
            raise ValueError('INVALID_RGB')
        self.last_frame_id=metadata['frame_id']
        return rgb
