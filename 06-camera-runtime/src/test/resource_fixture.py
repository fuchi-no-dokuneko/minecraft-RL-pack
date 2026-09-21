import base64,json,time
from pathlib import Path
import numpy as np
from PIL import Image
from frame_trace import FrameWorld
from camera_fixture import comparable


class ResourceWorld(FrameWorld):
    def view(self,camera,pack,pose=None,**config):
        args=dict(camera_id=camera,resource_pack_id=pack,mode='fixed');args.update(config)
        if pose is not None:args['pose']=pose
        expected=self.call('SetCamera',args)['view']
        path=Path(f'06-camera-runtime/data/{camera}/view.json')
        deadline=time.monotonic()+180
        while time.monotonic()<deadline:
            if path.exists():
                actual=json.loads(path.read_text())
                if actual.get('available') and actual.get('rendered_ns') and comparable(actual)==comparable(expected):
                    assert actual['rendered_ns']>actual['resource_ready_ns']>0
                    return actual
            time.sleep(.1)
        raise AssertionError(dict(camera=camera,expected=expected,actual=json.loads(path.read_text()) if path.exists() else None))

    def image(self,camera,name):
        result=self.call('Observe',dict(observation=dict(rgb=True,camera_id=camera)))
        f=result['frame'];rgb=np.frombuffer(base64.b64decode(f['rgb']),np.uint8).reshape(256,256,3)
        assert f['captured_ns']>f['resource_ready_ns']>0 and f['tick']==self.world['tick']
        Image.fromarray(rgb).save(f'fan-out/resource-{name}.png')
        return rgb,{k:v for k,v in f.items() if k!='rgb'}


def pose(x,y=65.2):return dict(x=x,y=y,z=-15.5,yaw=0,pitch=0,fov=45)
