import base64,json,math
from pathlib import Path
import numpy as np
from PIL import Image
from resource_fixture import ResourceWorld


def center(frame,position):
    rgb=np.frombuffer(base64.b64decode(frame['rgb']),np.uint8).reshape(256,256,3)
    r,g,b=np.moveaxis(rgb.astype(float),2,0)
    ys,xs=np.where((r>70)&(b>70)&(g<r*.5)&(g<b*.5))
    assert len(xs)>100,'magenta target missing'
    actual=np.array([(xs.min()+xs.max())/2,(ys.min()+ys.max())/2])
    pose=frame['camera_pose'];focal=128/math.tan(math.radians(pose['fov']/2))
    # The calibrated target is the center of the visible north face.
    x,y,z=position
    expected=np.array([128-focal*(x+.5-pose['x'])/(z-pose['z']),
                       128-focal*(y+.5-pose['y'])/(z-pose['z'])])
    return rgb,actual,expected


def main(count,camera_id='uat',world='a'):
    spec=json.loads(Path('06-camera-runtime/config/content-config/pixel-target.json').read_text())
    t=ResourceWorld(world,f'pixel-target-{count}');rows=[]
    try:
        t.call('Reset',dict(scene='gameplay',actors=spec['actors'],config=spec['config']))
        t.call('SetConfig',dict(mode='SPRINT'));actor=t.acquire('human_r')
        t.view(camera_id,'vanilla',spec['camera']['pose'])
        for index in range(count):
            op=dict(action_type='player_interact',args=dict(operation_id='interact_block',x=-2,y=65,z=-12,face='NORTH'))
            result=t.call('Step',dict(expected_tick=t.world['tick'],n_ticks=10,actions=[dict(actor,operation=op)],
                observation=dict(rgb=True,camera_id=camera_id,**spec['camera'])))
            snap=t.call('GetRegionSnapshot',dict(region=spec['region'],fields=['blocks'],expected_tick=t.world['tick']))
            targets=[r for r in snap['records'] if r['state']['block_id']=='minecraft:magenta_concrete']
            assert len(targets)==1,targets
            position=targets[0]['position'];assert position==[1 if index%2==0 else 0,64,-12],position
            frame=result['frame'];assert frame['tick']==snap['tick']==t.world['tick']
            assert frame['snapshot_id']==result['observation']['snapshot_id']
            rgb,actual,expected=center(frame,position)
            error=float(np.linalg.norm(actual-expected))
            row=dict(index=index,tick=frame['tick'],frame_id=frame['frame_id'],position=position,
                     actual=actual.tolist(),expected=expected.tolist(),error=error)
            rows.append(row)
            if index<2 or error>2:Image.fromarray(rgb).save(f'fan-out/pixel-target-{index}.png')
            assert error<=2,row
        print('NATIVE_PIXEL_TARGET_PASS',len(rows),max(r['error'] for r in rows))
    finally:
        Path('fan-out/pixel-target-results.json').write_text(json.dumps(rows,indent=2));t.close()


if __name__=='__main__':
    import sys
    main(int(sys.argv[1]) if len(sys.argv)>1 else 20,sys.argv[2] if len(sys.argv)>2 else 'uat',sys.argv[3] if len(sys.argv)>3 else 'a')
