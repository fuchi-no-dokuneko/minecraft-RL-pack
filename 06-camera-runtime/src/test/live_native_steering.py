import json,time
from pathlib import Path
from free_view_probe import FreeProbe
from native_ready import wait_view

p=FreeProbe();path=Path('fan-out/native-steering-result.json');result={}
def actor(s):return next(a for a in s['actors'] if a['actor_uuid']==s['lease']['actor_uuid'])
def drive(key):
    before=p.read();p.keys.key(key,True)
    try:
        time.sleep(.3);p.keys.tap('F9');after=p.wait(lambda s:s['tick']==before['tick']+10)
        assert actor(after)['vehicle_uuid']==actor(before)['vehicle_uuid']
        assert actor(after)['simulation_updates']-actor(before)['simulation_updates']==10
        return after
    finally:p.keys.key(key,False)
try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    wait_view(world_uuid=instance['world_uuid'],incarnation=instance['incarnation'])
    p.keys.focus();p.menu(0);p.wait(lambda s:bool(s.get('lease')));time.sleep(.8)
    p.button(3);p.step();mounted=p.wait(lambda s:bool(actor(s).get('vehicle_uuid')))
    p.call('SetCamera',dict(camera_id='uat',mode='third_person',actor_uuid=actor(mounted)['actor_uuid'],offset=[-4,3,-3],fov=60))
    p.view(lambda v:v['camera']['mode']=='third_person');time.sleep(.5)
    p.hold('w',.8);frozen=p.read()
    assert frozen['tick']==mounted['tick'] and actor(frozen)['position']==actor(mounted)['position']
    first=drive('w');second=drive('w')
    assert actor(second)['position'][0]>actor(mounted)['position'][0]+1
    turned=drive('d');assert abs(actor(turned)['yaw']-actor(second)['yaw'])>1
    view=p.view(lambda v:v['episode_id']==turned['episode_id'] and v['tick']==turned['tick'])
    rendered={r['entity_uuid']:r for r in view['vehicles_applied']}
    rider=actor(turned);boat=rider['vehicle_uuid']
    assert rendered[rider['entity_uuid']]['vehicle_uuid']==boat
    assert rendered[rider['entity_uuid']]['position']==rider['position']
    vehicle=next(v for v in view['vehicles'] if v['entity_uuid']==boat)
    assert rendered[boat]['position']==vehicle['position']
    result['states']=[actor(s) for s in (mounted,frozen,first,second,turned)]
    result['screenshot']=p.capture('native-boat-steering')
    p.keys.tap('Shift_L');time.sleep(.2);p.step()
    p.wait(lambda s:not actor(s).get('vehicle_uuid'))
    result.update(status='PASS',world_uuid=turned['world_uuid'],episode_id=turned['episode_id'],tick=turned['tick'])
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_WASD_F9_BOAT_STEERING_FREEZE_DISMOUNT_PASS',flush=True)
except Exception as error:
    result.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(result,indent=2));p.close('native-steering')
