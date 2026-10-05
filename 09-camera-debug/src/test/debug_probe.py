import json,time
from pathlib import Path

DATA=Path('06-camera-runtime/data/uat')
OUT=Path('fan-out/uat20261006-run/debug')
MEDIA=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft/debug-uat-20261006')


def config(**values):
    path=DATA/'debug-config.json';part=path.with_suffix('.pending')
    part.write_text(json.dumps(dict(dict(enabled=True,page=0,actor_index=0),**values)))
    part.replace(path)


def wait(world=None,enabled=True,status='SNAPSHOT READY',timeout=120,actor=None):
    end=time.monotonic()+timeout;value={}
    while time.monotonic()<end:
        try:
            value=json.loads((DATA/'debug-rendered.json').read_text())
            match=world is None or all(value.get(k)==world[k] for k in ('world_uuid','incarnation','episode_id','tick'))
            match=match and (actor is None or value.get('actor_uuid')==actor)
            if match and value['enabled']==enabled and (status is None or value['status']==status):return value
        except (OSError,ValueError,KeyError):pass
        time.sleep(.1)
    raise AssertionError(dict(expected=world,actual=value))


def screenshot(name):
    from native_capture import capture
    return str(capture(MEDIA/(name+'.png')))


def save(name,value):
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/(name+'.json')).write_text(json.dumps(value,indent=2))
