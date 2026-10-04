"""Native framebuffer recording; preserve world/tick sidecars."""
import json,math,time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
DATA=ROOT/'06-camera-runtime/data/uat'
MEDIA=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft/bugfix-20261005')
ENCODER=ROOT/'example-mvp/server/.local-tool-app/venv/lib/python3.12/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2'
active=None

def write(path,value):
    pending=path.with_suffix('.pending')
    pending.write_text(json.dumps(value));pending.replace(path)

def camera(t,position,target,fov=50):
    x,y,z=position;dx,dy,dz=[b-a for a,b in zip(position,target)]
    pose=dict(x=x,y=y,z=z,yaw=-math.degrees(math.atan2(dx,dz)),
        pitch=-math.degrees(math.atan2(dy,math.hypot(dx,dz))),fov=fov)
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',pose=pose))
    ready(t,pose)
    time.sleep(.8)
    return pose

def ready(t,pose=None):
    deadline=time.monotonic()+60
    while time.monotonic()<deadline:
        try:
            view=json.loads((DATA/'view.json').read_text())
            same=all(view.get(k)==t.world[k] for k in ['world_uuid','episode_id','tick'])
            same_pose=pose is None or all(abs(view['camera_pose'][k]-v)<.001 for k,v in pose.items())
            if same and same_pose and view.get('available'):return view
        except (OSError,ValueError,KeyError):pass
        time.sleep(.1)
    raise TimeoutError('UAT_VIEW_NOT_READY')

def start(clip):
    global active
    MEDIA.mkdir(parents=True,exist_ok=True)
    link=DATA/'recordings'
    if not link.exists():link.symlink_to(MEDIA/'recordings',target_is_directory=True)
    (MEDIA/'recordings').mkdir(exist_ok=True)
    if (link/clip).exists():raise FileExistsError(clip)
    write(DATA/'recording-control.json',dict(enabled=True,id=clip,encoder=str(ENCODER),fps=15))
    active=clip

def stop(clip):
    global active
    active=None
    write(DATA/'recording-control.json',dict(enabled=False))
    result=DATA/'recordings'/clip/'recording.json'
    deadline=time.monotonic()+35
    while time.monotonic()<deadline:
        if result.exists():
            value=json.loads(result.read_text())
            assert value['exit_code']==0 and not value['error'] and value['frames']>0,value
            return value
        time.sleep(.1)
    raise TimeoutError('UAT_RECORDING_NOT_CLOSED')

def cleanup():
    if active:stop(active)
