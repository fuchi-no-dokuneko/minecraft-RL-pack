import json
import subprocess
import time
from pathlib import Path
from storage_probe import StorageProbe

p=StorageProbe()
try:
    p.keys.focus();p.menu(0);state=p.wait(lambda s:s.get('lease') is not None)
    p.control_call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=state['lease']['actor_uuid'],
        pose=dict(x=0,y=69,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)))
    deadline=time.monotonic()+10
    while time.monotonic()<deadline:
        view=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
        if view['camera']['mode']=='fixed' and view['rendered_pose']['z']==-15.5:break
        time.sleep(.1)
    else:raise AssertionError('Fixed native view not rendered')
    p.keys.tap('g');p.view();p.keys.move(500,830);time.sleep(.4)
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',
        '/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/native-storage-final.png'],check=True)
    print('NATIVE_STORAGE_DEMO_FROZEN_OPEN')
finally:p.close('native-storage-demo')
