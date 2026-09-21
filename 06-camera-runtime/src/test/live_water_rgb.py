import base64,json,time
from pathlib import Path
import numpy as np
from PIL import Image
from gameplay_probe import GameplayProbe

t=GameplayProbe('b','water-rgb-trace');rows=[];out={}
path=Path('fan-out/water-rgb-result.json')
blocks=[dict(x=x,y=64,z=z,block='minecraft:water') for x in range(-3,4) for z in range(-14,-7)]
config=dict(scene_blocks=blocks,pickup_species=[])
actors=[dict(key='witch',species='witch_r',x=-12.5,z=-12.5)]
observation=dict(rgb=True,camera_id='uat',mode='fixed',pose=dict(x=.5,y=73,z=-10.5,yaw=0,pitch=90,fov=35))


def capture():
    value=t.call('Observe',dict(observation=observation));f=value['frame']
    assert f['tick']==t.world['tick'] and f['episode_id']==t.world['episode_id']
    assert f['snapshot_id']==value['observation']['snapshot_id']
    assert 'actor_uuid' not in f['camera']
    pixels=np.frombuffer(base64.b64decode(f['rgb']),dtype=np.uint8).reshape(256,256,3)
    name=f'water-rgb-{len(rows)}.png';Image.fromarray(pixels).save(Path('fan-out')/name)
    rows.append(dict(image=name,tick=f['tick'],episode_id=f['episode_id'],frame_id=f['frame_id'],
        snapshot_id=f['snapshot_id'],render_state=f.get('render_state_applied'),camera=f['camera']))
    return pixels


try:
    for replay in range(2):
        t.call('Reset',dict(scene='gameplay',actors=[dict(actors[0],key='previous')]))
        t.call('SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=t.actor()['actor_uuid']))
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=config))
        observation['mode']='free' if replay else 'fixed'
        t.call('SetConfig',dict(mode='SPRINT'));t.step(40)
        first=capture();time.sleep(1.2);second=capture()
        changed=int(np.any(first!=second,axis=2).sum())
        rows[-1]['frozen_changed_pixels']=changed
        assert changed==0,dict(frozen_changed_pixels=changed)
        if replay==0:
            baseline=first.copy();t.step(7);advanced=capture()
            changed=int(np.any(first!=advanced,axis=2).sum());rows[-1]['step_changed_pixels']=changed
            assert changed>0,'ANIMATION_DID_NOT_ADVANCE'
        else:
            changed=int(np.any(baseline!=first,axis=2).sum());rows[-2]['reset_changed_pixels']=changed
            assert changed==0,dict(reset_changed_pixels=changed)
    out.update(status='PASS',scope='Native water surface frozen frames and same-seed Reset')
    print('NATIVE_WATER_FROZEN_RGB_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    out['frames']=rows;path.write_text(json.dumps(out,indent=2));t.close()
