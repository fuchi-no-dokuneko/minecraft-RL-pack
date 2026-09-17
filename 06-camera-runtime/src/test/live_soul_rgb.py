import base64,json,math,time
from pathlib import Path
import numpy as np
from PIL import Image
from gameplay_probe import GameplayProbe
from soul_water_case import reset,state

t=GameplayProbe('b','soul-rgb-trace');rows=[];path=Path('fan-out/soul-rgb-result.json')


def capture(result):
    frame=result['frame'];orb=state(t)
    assert frame['tick']==orb['tick'] and frame['snapshot_id']==result['observation']['snapshot_id']
    applied=frame['souls_applied'];assert len(applied)==1
    assert applied[0]['position']==orb['position'] and applied[0]['soul_count']==5
    pixels=np.frombuffer(base64.b64decode(frame['rgb']),dtype=np.uint8).reshape(256,256,3)
    f=pixels.astype(float);green=(f[:,:,1]>100)&(f[:,:,1]>1.4*f[:,:,0])&(f[:,:,1]>1.4*f[:,:,2])
    ys,xs=np.where(green);assert len(xs)>3,'SOUL_NOT_VISIBLE'
    # Native XP quad centre: (.75-.25)/2 * .3, after world y+.1.
    projected=[127.5,127.5-.075*128/(2.4*math.tan(math.radians(17.5)))]
    centre=[float(xs.mean()),float(ys.mean())]
    error=math.dist(centre,projected);assert error<=2,(centre,projected,error)
    name=f'soul-rgb-{len(rows)}.png';Image.fromarray(pixels).save(Path('fan-out')/name)
    rows.append(dict(tick=frame['tick'],frame_id=frame['frame_id'],snapshot_id=frame['snapshot_id'],
        applied=applied,green_pixels=len(xs),centroid=centre,projected=projected,error_pixels=error,image=name))
    return pixels,green


try:
    reset(t,height=65.25)
    for tick in (0,300):
        t.advance(tick);orb=state(t);x,y,z=orb['position']
        pose=dict(x=x,y=y+2.5,z=z,yaw=0,pitch=90,fov=35)
        observation=dict(rgb=True,camera_id='uat',mode='fixed',pose=pose)
        value=t.call('Observe',dict(observation=observation))
        first,mask=capture(value);time.sleep(.5)
        second,next_mask=capture(t.call('Observe',dict(observation=observation)))
        assert np.array_equal(mask,next_mask),'FROZEN_SOUL_MASK_CHANGED'
        assert np.array_equal(first[mask],second[mask]),'FROZEN_SOUL_PIXELS_CHANGED'
        rows[-1]['whole_frame_changed_pixels']=int(np.any(first!=second,axis=2).sum())
    result=dict(status='PASS',episode_id=t.world['episode_id'],frames=rows)
    print('NATIVE_SOUL_RGB_PROJECTION_FROZEN_SUBJECT_PASS',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),frames=rows);raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
