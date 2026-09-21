import argparse,json
from pathlib import Path
from resource_fixture import ResourceWorld

parser=argparse.ArgumentParser();parser.add_argument('worlds',nargs='+',choices=('a','b'))
args=parser.parse_args();out={}
for name in args.worlds:
    t=ResourceWorld(name,'capacity-view-'+name)
    try:
        t.call('Reset',dict(scene='castle_smoke',seed=11))
        actor=t.actor()['actor_uuid'];context='train-'+name
        pose=dict(offset=[-3,4,0],fov=50)
        view=t.view(context,'vanilla',pose,mode='tracking',actor_uuid=actor)
        if name=='b':t.view('uat','vanilla',pose,mode='tracking',actor_uuid=actor)
        pixels,frame=t.image(context,'capacity-'+name)
        result=t.call('Observe');timings=result['timings']
        assert all(timings[k]>=0 for k in ('platform_queue_ms','worldlink_roundtrip_ms','driver_queue_ms','driver_operation_ms'))
        assert timings['worldlink_roundtrip_ms']>=timings['driver_operation_ms']+timings['driver_queue_ms']
        out[name]=dict(world=t.world,view=view,frame=frame,timings=timings)
        print(name,'NATIVE_RENDER_AND_TIMINGS_READY',flush=True)
    finally:t.close()
Path('fan-out/capacity-view-readiness.json').write_text(json.dumps(out,indent=2))
