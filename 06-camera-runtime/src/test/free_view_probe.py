import json,time,subprocess
from pathlib import Path
from native_probe import Probe


class FreeProbe(Probe):
    def __init__(self):super().__init__();self.calls=[];self.views=[]
    def call(self,operation,args=None):
        state=self.read();result=self.client.call(state,operation,args,state.get('env_session_id',''))
        self.calls.append(dict(operation=operation,args=args,result=result))
        assert result['code']=='OK',result
        return result
    def view(self,condition=lambda v:True):
        end=time.monotonic()+12
        while time.monotonic()<end:
            value=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
            if condition(value):self.views.append(value);return value
            time.sleep(.1)
        raise AssertionError(('CAMERA_VIEW_TIMEOUT',value))
    def hold(self,key,seconds=.4):
        self.keys.key(key,True)
        try:time.sleep(seconds)
        finally:self.keys.key(key,False)
        time.sleep(.7)
    def capture(self,name):
        path=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
        subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(path)],check=True)
        return str(path)
    def close(self,name):
        for key in ('w','a','s','d','Control_L'):self.keys.key(key,False)
        Path(f'fan-out/{name}-api.json').write_text(json.dumps(self.calls,indent=2))
        Path(f'fan-out/{name}-views.json').write_text(json.dumps(self.views,indent=2))
        super().close(name)


def pose_matches(view):
    a,b=view['camera_pose'],view['rendered_pose']
    return all(abs(a[k]-b[k])<1e-4 for k in ('x','y','z','yaw','pitch','fov'))
