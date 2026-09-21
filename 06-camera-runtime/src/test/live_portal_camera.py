import base64,json,subprocess,time
from pathlib import Path
from PIL import Image
from portal_fixture import PortalWorld
from native_ready import wait_view

t=PortalWorld('b','portal-camera-trace');out={}
try:
    frame=t.prepare();actor=t.actor('human_r')
    t.call('SetCamera',dict(camera_id='uat',mode='first_person',actor_uuid=actor['actor_uuid']))
    wait_view(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'])
    t.step(100,[frame]);out['world']=t.world.copy()
    initial=t.client.call(t.world,'Observe',dict(observation=dict(rgb=True,camera_id='uat')),t.env)
    out['initial']={k:v for k,v in initial.items() if k not in ('frame','observation')}
    assert initial['code'] in ('OK','OBSERVATION_UNAVAILABLE'),initial['code']
    if initial['code']!='OK':assert initial['sampling']=='discard'
    wait_view(world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],tick=100,
        dimension_id='minecraft:the_nether')
    out['frame']=t.call('Observe',dict(observation=dict(rgb=True,camera_id='uat')))
    rgb=out['frame']['frame'];assert rgb['dimension_id']=='minecraft:the_nether'
    assert rgb['shape']==[256,256,3] and rgb['tick']==100
    assert rgb['rendered_dimension']=='minecraft:the_nether'
    Image.frombytes('RGB',(256,256),base64.b64decode(rgb['rgb'])).save('fan-out/portal-camera-rgb.png')
    time.sleep(1);t.call('Observe');assert t.world['tick']==100
    path='/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/portal-camera-native.png'
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',path],check=True)
    out['native_image']=path
    out['view']=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
    out['status']='PASS';print('NATIVE_PORTAL_CAMERA_DIMENSION_RGB_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/portal-camera-result.json').write_text(json.dumps(out,indent=2));t.close()
