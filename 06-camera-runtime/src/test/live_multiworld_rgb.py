import base64,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image
from resource_fixture import ResourceWorld

worlds=[];out={};specs={}


def sample(t,name,count):
    rows=[];spec=specs[name];lease=dict(t.leases[0],look=dict(yaw=0,pitch=0))
    for i in range(count):
        result=t.call('Step',dict(expected_tick=t.world['tick'],n_ticks=10,actions=[lease],observation=spec))
        f=result['frame'];obs=result['observation']
        assert all(f[k]==obs[k] for k in ('world_uuid','incarnation','episode_id','tick','snapshot_id'))
        assert f['camera_id']==spec['camera_id'] and f['resource_pack_id']==spec['resource_pack_id']
        pixels=np.frombuffer(base64.b64decode(f['rgb']),dtype=np.uint8).reshape(256,256,3)
        assert pixels.std()>5 and result['actual_ticks']==10
        rows.append({k:f[k] for k in ('frame_id','tick','camera_id','world_uuid','capture_duration_ns')})
        if i==count-1:Image.fromarray(pixels).save(f'fan-out/multiworld-{name}.png')
    return rows


try:
    for name in ('a','b'):
        t=ResourceWorld(name,'multiworld-rgb-'+name);worlds.append(t)
        t.call('Reset',dict(scene='castle_smoke',seed=11));t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
        specs[name]=dict(rgb=True,camera_id='train-'+name,mode='first_person',actor_uuid=t.actor()['actor_uuid'],resource_pack_id='vanilla' if name=='a' else 'training')
        t.call('SetCamera',{k:v for k,v in specs[name].items() if k!='rgb'})
    for name,t in zip(('a','b'),worlds):
        t.view('train-'+name,specs[name]['resource_pack_id'],mode='first_person',actor_uuid=t.actor()['actor_uuid'])
    for batch in range(2):
        with ThreadPoolExecutor(2) as pool:
            results=list(pool.map(lambda pair:sample(*pair,50),zip(worlds,('a','b'))))
        out[str(batch)]=results
        if batch==0:
            b=worlds[1];b.call('SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=b.actor()['actor_uuid'],resource_pack_id='vanilla',pose=dict(offset=[-3,4,0],fov=50)))
    ids=[r['frame_id'] for values in out.values() for rows in values for r in rows]
    assert len(set(ids))==len(ids)==200
    out['status']='PASS';print('TWO_NATIVE_TRAINING_RENDERERS_200_FRAMES_UAT_ISOLATION_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    for t in worlds:t.close()
    Path('fan-out/multiworld-rgb-result.json').write_text(json.dumps(out,indent=2))
