"""Read the capture-only CraftGround fork through an immutable mapped RGB frame."""
import json,time,shutil
from pathlib import Path
import numpy as np
from .paths import ROOT
from .frames import FrameGate

CAPTURE=ROOT/'client-observer/.local-tool-app/capture'

def capture(client,actor='human',camera='fixed',pack='baseline',output=None,**overrides):
    before=client.call('Observe');start=time.perf_counter()
    hashes=json.loads((ROOT/'evidence/assets/resourcepacks.json').read_text())
    q={'frame_id':time.time_ns(),'episode_id':before['data']['episode_id'],
      'server_tick':before['tick'],'actor_id':actor,'camera_id':camera,
      'resource_pack':pack,'resource_hash':hashes.get(pack,{}).get('sha256','missing')}
    q.update(overrides);CAPTURE.mkdir(parents=True,exist_ok=True)
    temporary=CAPTURE/'request.tmp';temporary.write_text(json.dumps(q));temporary.replace(CAPTURE/'request.json')
    metadata=CAPTURE/f"frame-{q['frame_id']}.json"
    deadline=time.monotonic()+45
    while not metadata.exists():
        if time.monotonic()>deadline:raise TimeoutError('OBSERVER_CAPTURE_TIMEOUT')
        time.sleep(.1)
    result=json.loads(metadata.read_text());result['wall_seconds']=time.perf_counter()-start
    result['tick_after_capture']=client.call('Observe')['tick']
    rgb=None
    if result.get('ready'):
        path=CAPTURE/f"rgb-{q['frame_id']}.bin"
        mapped=np.memmap(path,mode='r',dtype=np.uint8,shape=(128,128,3))
        rgb=np.array(mapped);del mapped
        gate=FrameGate(q['episode_id'],actor,q['server_tick'],q['resource_hash'],
          loaded_at_ns=result['resource_loaded_at_ns'])
        gate.accept(rgb,result)
    if output:
        output=Path(output);output.mkdir(parents=True,exist_ok=True)
        for prefix,extension in [('raw','png'),('rgb','bin')]:
            source=CAPTURE/f"{prefix}-{q['frame_id']}.{extension}"
            if source.exists():shutil.copy2(source,output/source.name)
        (output/(metadata.name)).write_text(json.dumps(result,indent=2))
    return rgb,result

if __name__=='__main__':
    import argparse
    from .rpc import Client
    p=argparse.ArgumentParser();p.add_argument('--camera',default='fixed')
    p.add_argument('--actor',default='human');p.add_argument('--pack',default='baseline')
    p.add_argument('--output',default='evidence/render/current');a=p.parse_args()
    c=Client();_,result=capture(c,a.actor,a.camera,a.pack,a.output);c.close()
    print(json.dumps(result));raise SystemExit(0 if result['ready'] else 1)
