import json,subprocess,time
from pathlib import Path
from camera_fixture import CameraWorld
from native_keys import Keys
from native_ready import wait_view

t=CameraWorld('b','revived-camera-trace');keys=Keys();views=[];path=Path('fan-out/revived-camera-result.json')
try:
    expected=json.loads(Path('fan-out/mcp-revive-tool-result.json').read_text())
    assert expected['status']=='PASS' and expected['episode_id']==t.world['episode_id']
    first=expected['evidence']['actors'][0];x,y,z=first['position']
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=first['actor_uuid'],pose=dict(x=x,y=y+4,z=z+2.5,yaw=180,pitch=40,fov=60)))
    wait_view(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'])
    keys.focus();before=t.world['tick']
    for actor in expected['evidence']['actors']:
        x,y,z=actor['position']
        view=t.view(mode='fixed',actor_uuid=actor['actor_uuid'],
            pose=dict(x=x,y=y+4,z=z+2.5,yaw=180,pitch=40,fov=60))
        rendered=next(a for a in view['actors'] if a['actor_uuid']==actor['actor_uuid'])
        assert rendered['entity_uuid']==actor['entity_uuid'] and rendered['life_index']==2
        assert view['tick']==before==14
        time.sleep(.3)
        image=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/('revived-'+actor['species']+'.png')
        subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(image)],check=True)
        views.append(dict(species=actor['species'],image=str(image),view=view))
    t.call('Observe');assert t.world['tick']==before
    path.write_text(json.dumps(dict(status='PASS',episode_id=t.world['episode_id'],views=views),indent=2))
    print('FOUR_NATIVE_REVIVED_ACTOR_VIEWS_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),views=views),indent=2));raise
finally:keys.close();t.close()
