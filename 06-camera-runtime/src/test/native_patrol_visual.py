import argparse,json
import subprocess
from pathlib import Path
from live_session import LiveWorld

root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser();p.add_argument('--world',choices=('a','b'),default='a')
p.add_argument('--evidence',default='native-patrol-visual')
p.add_argument('--output',type=Path,default=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules'))
args=p.parse_args();cache=args.output;cache.mkdir(parents=True,exist_ok=True)
spec=json.loads((root/'02-minecraft-runtime/config/content-config/patrol-demo.json').read_text())
(root/'06-camera-runtime/data/uat/camera.json').write_text(json.dumps(spec['camera']))
t=LiveWorld(args.world,args.evidence)
try:
    for index in range(3):
        t.step(70)
        result=t.call('Observe',dict(observation=dict(rgb=True,camera_id='uat',mode='fixed',pose=spec['camera'])))
        assert result['frame']['tick']==t.world['tick']
        path=cache/f'native-patrol-{index}.png'
        subprocess.run(['06-camera-runtime/capture.sh',str(path)],check=True)
        (cache/f'native-patrol-{index}.json').write_text(json.dumps(dict(
            camera=spec['camera'],world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
            tick=t.world['tick'],actor=t.actor('human_s'),frame_id=result['frame']['frame_id']),indent=2))
    print('NATIVE_PATROL_THREE_FROZEN_GUI_CAPTURES')
finally:
    t.heartbeat.close()
    t.call('ReleaseEnvironment',dict(mode='PLAY'))
    t.client.close()
