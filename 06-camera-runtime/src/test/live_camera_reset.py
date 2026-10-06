import json,time
from pathlib import Path
from camera_fixture import CameraWorld
from free_view_probe import FreeProbe
from native_ready import wait_view

t=CameraWorld('b','camera-reset-trace');p=FreeProbe();closed=False;result={}
path=Path('fan-out/camera-reset-result.json')
try:
    # Let native client particles enter their active queues before Reset.
    start=t.world['tick'];deadline=time.monotonic()+10
    t.call('SetConfig',dict(mode='PLAY'))
    while t.world['tick']<start+5:
        assert time.monotonic()<deadline,'PLAY_WARMUP_TIMEOUT'
        time.sleep(.1);t.call('Observe')
    t.call('SetConfig',dict(mode='FROZEN'))
    actor=t.world['actors'][-1];x,y,z=actor['position']
    before=t.view(mode='tracking',actor_uuid=actor['actor_uuid'],offset=[0,4,2.5],fov=60)
    assert int(before['particle_count'])>0,before
    old=t.world['episode_id']
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(
        key='camera-reset-human',species='human_r',x=.5,z=-12.5)]))
    episode=t.world['episode_id'];assert episode!=old
    failed=p.view(lambda v:v['episode_id']==episode and v['code']=='ACTOR_UNKNOWN')
    assert failed['available'] is False and 'rendered_ns' not in failed and failed['tick']==0
    assert failed['particle_reset']['episode_id']==episode
    assert int(failed['particle_reset']['before'])>0 and failed['particle_reset']['after']=='0'
    p.keys.focus();time.sleep(.4)
    result['unavailable_image']=p.capture('native-camera-unavailable')
    result.update(before=before,unavailable=failed)
    t.close();closed=True
    p.wait(lambda s:s['episode_id']==episode)
    p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    restored=p.view(lambda v:v['episode_id']==episode and v.get('available') and v['camera']['mode']=='first_person')
    assert restored['code']=='OK' and restored['rendered_ns'] and restored['tick']==0
    actor=state['actors'][0]
    p.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=actor['actor_uuid'],
        pose=dict(x=.5,y=67.5,z=-15.5,yaw=0,pitch=40,fov=50)))
    view=p.view(lambda v:v['episode_id']==episode and v['camera']['mode']=='fixed' and v.get('available'))
    time.sleep(.4);result['recovered_image']=p.capture('native-camera-recovered')
    assert p.call('Observe')['observation']['tick']==0
    result.update(status='PASS',restored=restored,detail_view=view)
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_STALE_CAMERA_INVALIDATED_PARTICLES_RESET_F6_RECOVERY_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(result,indent=2))
    if not closed:t.close()
    p.close('camera-reset')
