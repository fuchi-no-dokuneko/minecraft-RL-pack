import json,time,sys
from pathlib import Path
from native_ready import wait_view
from free_view_probe import FreeProbe,pose_matches

observer='--observe-only' in sys.argv;name='free-observer' if observer else 'free-camera'
p=FreeProbe();path=Path(f'fan-out/{name}-result.json');path.unlink(missing_ok=True)
try:
    wait_view();p.keys.focus();saved=p.view()['camera']
    original=dict(saved,pose=dict(saved['pose'],y=70.5,pitch=50,fov=60))
    p.menu(2 if observer else 0);p.wait(lambda s:bool(s.get('lease'))!=observer)
    p.call('SetCamera',original);p.view(lambda v:v['camera']['mode']=='fixed');time.sleep(.5)
    before=p.call('Observe')['observation'];assert before['mode']=='FROZEN'
    events=p.call('GetEvents')['events']
    cameras=p.call('GetCameras')['cameras']
    train=next(v['camera'] for v in cameras if v['camera']['camera_id']=='train')
    p.keys.tap('F8');initial=p.view(lambda v:v['camera']['mode']=='free')
    p.hold('w');moved=p.view(lambda v:v['rendered_pose']['z']>initial['rendered_pose']['z']+.2)
    p.hold('space');raised=p.view(lambda v:v['rendered_pose']['y']>moved['rendered_pose']['y']+.2)
    p.hold('Shift_L');lowered=p.view(lambda v:v['rendered_pose']['y']<raised['rendered_pose']['y']-.2)
    for x in (4,8,12):p.keys.move(x,0);time.sleep(.3)
    turned=p.view(lambda v:abs(v['rendered_pose']['yaw']-lowered['rendered_pose']['yaw'])>.2)
    p.keys.tap('F7');time.sleep(.5)
    after=p.call('Observe')['observation']
    for key in ('episode_id','tick','actors','ground_souls','damage_ledger','shared_storage'):assert after[key]==before[key],key
    assert p.call('GetEvents')['events']==events
    assert all(pose_matches(v) for v in (initial,moved,raised,lowered,turned))
    assert next(v['camera'] for v in p.call('GetCameras')['cameras'] if v['camera']['camera_id']=='train')==train
    screenshot=p.capture('native-'+name)
    p.keys.tap('F8');restored=p.view(lambda v:v['camera']['mode']=='fixed')
    assert restored['camera']==original and pose_matches(restored)
    p.call('SetCamera',saved);p.view(lambda v:v['camera']==saved)
    path.write_text(json.dumps(dict(status='PASS',world_uuid=before['world_uuid'],tick=after['tick'],
        poses={k:v['rendered_pose'] for k,v in [('initial',initial),('moved',moved),('raised',raised),('lowered',lowered),('turned',turned),('restored',restored)]},
        train_camera=train,screenshot=screenshot),indent=2))
    print('NATIVE_FREE_CAMERA_KEYS_MOUSE_F7_ISOLATION_AND_RETURN_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error)),indent=2));raise
finally:
    try:
        if p.view()['camera']['mode']=='free':
            p.keys.tap('F8');p.view(lambda v:v['camera']['mode']!='free')
    finally:p.close(name)
