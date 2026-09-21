import json
from pathlib import Path
from resource_fixture import ResourceWorld

t=ResourceWorld('b','patrol-armor-view');out={}
try:
    t.call('Observe');actor=t.actor('human_s')
    assert actor['armor']==6 and actor['life_state']=='ALIVE'
    view=t.view('uat','vanilla',mode='tracking',actor_uuid=actor['actor_uuid'],offset=[-3,4,0],fov=50)
    _,frame=t.image('uat','patrol-armor')
    assert view['camera_pose']['x']==actor['position'][0]-3
    out=dict(status='PASS',actor=actor,view=view,frame=frame)
    print('NATIVE_ARMORED_HUMAN_S_FRAME_PASS')
finally:
    t.close();Path('fan-out/patrol-armor-view.json').write_text(json.dumps(out,indent=2))
