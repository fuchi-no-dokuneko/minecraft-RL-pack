import json
import math
from pathlib import Path
from damage_probe import DamageProbe
from fire_weapon_cases import setup,check
from camera_fixture import CameraWorld
from native_ready import wait_view

class FireView(DamageProbe):rendered=CameraWorld.rendered

t=FireView('b','fire-native-view-trace')
try:
    frame,target,weapon=setup(t);t.step(25)
    actor=next(a for a in t.world['actors'] if a['actor_uuid']==target['actor_uuid'])
    x,y,z=actor['position']
    pose=dict(x=x+3,y=y+4.5,z=z-3,yaw=45,pitch=math.degrees(math.atan2(3.1,math.sqrt(18))),fov=50)
    expected=t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=target['actor_uuid'],pose=pose))['view']
    wait_view(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'])
    view=t.rendered(expected);ledger=check(t,frame,target,weapon)
    Path('fan-out/fire-native-view.json').write_text(json.dumps(dict(input_source='API',view=view,ledger=ledger),indent=2))
    print('NATIVE_BURN_VIEW_READY',flush=True)
finally:t.close()
