import json
import subprocess
from pathlib import Path
from live_session import LiveWorld

root=Path(__file__).resolve().parents[3]
cache=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')
spec=json.loads((root/'02-minecraft-runtime/config/content-config/patrol-demo.json').read_text())
(root/'06-camera-runtime/data/uat/camera.json').write_text(json.dumps(spec['camera']))
t=LiveWorld('a','native-patrol-visual')
try:
    for index in range(3):
        t.step(70)
        result=t.call('Observe',dict(observation=dict(rgb=True,camera_id='uat',mode='fixed',pose=spec['camera'])))
        assert result['frame']['tick']==t.world['tick']
        path=cache/f'native-patrol-{index}.png'
        subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(path)],check=True)
        (cache/f'native-patrol-{index}.json').write_text(json.dumps(dict(
            camera=spec['camera'],world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
            tick=t.world['tick'],actor=t.actor('human_s'),frame_id=result['frame']['frame_id']),indent=2))
    print('NATIVE_PATROL_THREE_FROZEN_GUI_CAPTURES')
finally:
    t.heartbeat.close()
    t.call('ReleaseEnvironment',dict(mode='PLAY'))
    t.client.close()
