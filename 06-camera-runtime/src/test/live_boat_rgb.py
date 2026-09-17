import base64,json,time
from pathlib import Path
import numpy as np
from PIL import Image
from gameplay_probe import GameplayProbe
from boat_fixture import reset,act

t=GameplayProbe('b','boat-rgb-trace');rows=[];path=Path('fan-out/boat-rgb-result.json')
def capture(result):
    frame=result['frame'];rider=t.actor('human_r');boat=rider['vehicle_uuid']
    rendered={r['entity_uuid']:r for r in frame['vehicles_applied']}
    assert rendered[rider['entity_uuid']]['vehicle_uuid']==boat
    assert rendered[rider['entity_uuid']]['position']==rider['position']
    vehicle=next(v for v in frame['vehicles'] if v['entity_uuid']==boat)
    assert rendered[boat]['position']==vehicle['position']
    assert frame['tick']==t.world['tick'] and frame['snapshot_id']==result['observation']['snapshot_id']
    pixels=np.frombuffer(base64.b64decode(frame['rgb']),dtype=np.uint8).reshape(256,256,3)
    assert pixels.std()>5
    name=f'boat-rgb-{len(rows)}.png';Image.fromarray(pixels).save(Path('fan-out')/name)
    rows.append(dict(tick=frame['tick'],frame_id=frame['frame_id'],snapshot_id=frame['snapshot_id'],
        shape=list(pixels.shape),vehicles=frame['vehicles_applied'],image=name))
    return pixels
try:
    f,boat=reset(t,wide=True);t.call('SetConfig',dict(mode='SPRINT'))
    t.step(1,[act(f,'interact_entity',entity_uuid=boat['entity_uuid'])])
    observation=dict(rgb=True,camera_id='uat',mode='third_person',actor_uuid=f['actor_uuid'],offset=[-4,3,-3],fov=60)
    for ticks,move in [(20,dict(world_dx=1,world_dz=0)),(10,dict(world_dx=0,world_dz=1))]:
        value=t.call('Step',dict(expected_tick=t.world['tick'],n_ticks=ticks,
            actions=[dict(f,look=dict(yaw=270,pitch=0),move=move)],observation=observation))
        first=capture(value);time.sleep(.4)
        second=capture(t.call('Observe',dict(observation=observation)))
        assert np.array_equal(first,second),dict(changed_pixels=int(np.any(first!=second,axis=2).sum()))
    path.write_text(json.dumps(dict(status='PASS',frames=rows),indent=2))
    print('NATIVE_MOUNTED_RGB_POSES_LINKS_FROZEN_FRAMES_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),frames=rows),indent=2));raise
finally:t.close()
