import json,subprocess,time
from pathlib import Path
from gameplay_probe import GameplayProbe
from camera_fixture import CameraWorld
from soul_water_case import reset,state
from native_ready import wait_view
from native_keys import Keys


class WaterView(CameraWorld,GameplayProbe):
    pass


t=WaterView('b','soul-camera-trace');keys=Keys();rows=[]
path=Path('fan-out/soul-camera-result.json')
pose=dict(x=3.5,y=72,z=-11.5,yaw=0,pitch=90,fov=50)
try:
    reset(t,height=65.25);t.call('SetCamera',dict(camera_id='uat',mode='fixed',pose=pose))
    wait_view(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'])
    for tick in (0,300):
        t.advance(tick);orb=state(t);view=t.view(mode='fixed',pose=pose)
        assert view['tick']==tick and not view['actors']
        assert len(view['souls_applied'])==1
        applied=view['souls_applied'][0]
        assert applied['position']==orb['position'] and applied['soul_count']==orb['count']
        for detail in (False,True):
            if detail:
                x,y,z=orb['position']
                view=t.view(mode='fixed',pose=dict(x=x,y=y+2.5,z=z,yaw=0,pitch=90,fov=35))
            keys.focus();time.sleep(.4)
            suffix='detail' if detail else 'overview'
            image=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/f'native-soul-water-{tick}-{suffix}.png'
            subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(image)],check=True)
            rows.append(dict(tick=tick,orb=orb,view=view,image=str(image)))
    assert rows[-1]['orb']['position'][0]>rows[0]['orb']['position'][0]+1
    result=dict(status='PASS',episode_id=t.world['episode_id'],rows=rows,
        scope='Native view of API-driven water motion; visual inspection required')
    print('NATIVE_SOUL_WATER_VIEWS_CAPTURED',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),rows=rows);raise
finally:
    path.write_text(json.dumps(result,indent=2));keys.close();t.close()
