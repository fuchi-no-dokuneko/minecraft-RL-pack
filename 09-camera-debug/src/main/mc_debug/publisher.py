import json, os, signal, time
from pathlib import Path
import httpx
from mc_contracts.endpoint import control


def write(path, value):
    part=path.with_suffix('.pending')
    part.write_text(json.dumps(value, ensure_ascii=False))
    part.replace(path)


def main():
    app=Path(os.environ['MC_APP']); context=os.environ.get('MC_CONTEXT') or 'uat'
    camera=app.parent/'06-camera-runtime/data'/context
    camera.mkdir(parents=True,exist_ok=True)
    config=camera/'debug-config.json'
    if not config.exists():write(config,dict(enabled=True,page=0,actor_index=0))
    running=True
    def stop(*_):
        nonlocal running
        running=False
    signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
    with httpx.Client(base_url=control()['url'],verify=False,trust_env=False,timeout=5) as client:
        while running:
            try:
                view=json.loads((camera/'view.json').read_text())
                if not view.get('available'):raise ValueError('Camera not ready')
                args={k:view[k] for k in ('incarnation','episode_id','tick')}
                result=client.get(f"/api/debug/worlds/{view['world_uuid']}",params=args).json()
                result.update(view_seq=view['view_seq'],camera_id=context,received_ns=time.monotonic_ns())
            except (OSError,ValueError,KeyError,httpx.HTTPError) as error:
                result=dict(code='DEBUG_UNAVAILABLE',reason=type(error).__name__)
            write(camera/'debug-state.json',result)
            time.sleep(.1)
    write(camera/'debug-state.json',dict(code='DEBUG_STOPPED'))


if __name__=='__main__':main()
