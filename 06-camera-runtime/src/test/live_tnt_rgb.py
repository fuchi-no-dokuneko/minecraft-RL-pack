import base64,json,time
from pathlib import Path
import numpy as np
from PIL import Image
from weapon_probe import WeaponProbe
from tnt_view_probe import check
from native_ready import wait_view

t=WeaponProbe('b','tnt-rgb-trace');rows=[];out={}


def capture(value):
    frame=value['frame'];obs=value['observation']
    assert all(frame[k]==obs[k] for k in ('world_uuid','episode_id','tick','snapshot_id'))
    check(frame,obs['tnt_projectiles'])
    pixels=np.frombuffer(base64.b64decode(frame['rgb']),dtype=np.uint8).reshape(256,256,3)
    assert pixels.std()>5
    name=f'tnt-rgb-{len(rows)}.png';Image.fromarray(pixels).save(Path('fan-out')/name)
    rows.append(dict(tick=frame['tick'],frame_id=frame['frame_id'],snapshot_id=frame['snapshot_id'],
        expected=frame['tnt_entities'],actual=frame['tnt_applied'],shots=obs['tnt_projectiles'],image=name))
    return pixels


try:
    t.setup();t.step(1,[dict(t.frame,operation=dict(action_type='fire_tnt',args={}))])
    observation=dict(rgb=True,camera_id='uat',mode='fixed',
        pose=dict(x=3,y=70,z=-12.5,yaw=0,pitch=90,fov=35))
    t.call('SetCamera',{k:v for k,v in observation.items() if k!='rgb'})
    wait_view(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'])
    first=capture(t.call('Observe',dict(observation=observation)));time.sleep(1)
    second=capture(t.call('Observe',dict(observation=observation)))
    assert rows[0]['actual']==rows[1]['actual']
    assert np.array_equal(first[80:176,80:176],second[80:176,80:176]),'FROZEN_TNT_PIXELS_CHANGED'
    t.step(1);capture(t.call('Observe',dict(observation=observation)))
    assert rows[-1]['shots'][0]['travelled']==4
    t.step(10);capture(t.call('Observe',dict(observation=observation)));assert not rows[-1]['actual']
    t.release_actors();t.setup();t.step(1,[dict(t.frame,operation=dict(action_type='fire_tnt',args={}))])
    capture(t.call('Observe',dict(observation=observation)));assert rows[-1]['actual']
    t.release_actors();t.setup();capture(t.call('Observe',dict(observation=observation)));assert not rows[-1]['actual']
    out.update(status='PASS',frames=rows);print('TNT_RGB_POSE_FUSE_FREEZE_IMPACT_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error),frames=rows);raise
finally:Path('fan-out/tnt-rgb-result.json').write_text(json.dumps(out,indent=2));t.close()
