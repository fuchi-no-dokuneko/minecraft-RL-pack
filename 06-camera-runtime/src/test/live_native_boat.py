import json,time
from pathlib import Path
from free_view_probe import FreeProbe
from native_ready import wait_view

p=FreeProbe();path=Path('fan-out/native-boat-result.json');result={}
def actor(state):return next(a for a in state['actors'] if a['actor_uuid']==state['lease']['actor_uuid'])
try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    wait_view(world_uuid=instance['world_uuid'],incarnation=instance['incarnation'])
    p.keys.focus();p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    assert not actor(state).get('vehicle_uuid')
    time.sleep(.8);before=p.read()['tick'];p.button(3)
    assert p.read()['tick']==before
    p.step();mounted=p.wait(lambda s:bool(actor(s).get('vehicle_uuid')))
    result['mounted']=actor(mounted)
    p.call('SetCamera',dict(camera_id='uat',mode='third_person',actor_uuid=actor(mounted)['actor_uuid'],offset=[-4,3,-3],fov=60))
    p.view(lambda v:v['camera']['mode']=='third_person');time.sleep(.5)
    result['screenshot']=p.capture('native-boat-mounted')
    before=p.read()['tick'];p.keys.key('Shift_L',True);time.sleep(.2);p.keys.key('Shift_L',False);time.sleep(.2)
    assert p.read()['tick']==before
    p.step();dismounted=p.wait(lambda s:not actor(s).get('vehicle_uuid'));result['dismounted']=actor(dismounted)
    assert dismounted['tick']==before+1
    result.update(status='PASS',world_uuid=dismounted['world_uuid'],episode_id=dismounted['episode_id'],tick=dismounted['tick'],events=p.call('GetEvents'))
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_MOUSE_BOAT_BOARD_SHIFT_DISMOUNT_PASS',flush=True)
except Exception as error:
    result.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(result,indent=2));p.close('native-boat')
