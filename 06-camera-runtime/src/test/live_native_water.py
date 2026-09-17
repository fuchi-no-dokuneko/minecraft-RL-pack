import json,time
from pathlib import Path
from free_view_probe import FreeProbe
from native_ready import wait_view

p=FreeProbe();result={};path=Path('fan-out/native-water-result.json')
def actor(s):return next(a for a in s['actors'] if a['actor_uuid']==s['lease']['actor_uuid'])
def advance(tick):
    while p.read()['tick']<tick:
        before=p.read()['tick'];p.keys.tap('F9');p.wait(lambda s:s['tick']==before+10)
    return p.read()
try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    wait_view(world_uuid=instance['world_uuid'],incarnation=instance['incarnation'])
    p.keys.focus();p.menu(0);owned=p.wait(lambda s:bool(s.get('lease')))
    p.call('SetCamera',dict(camera_id='uat',mode='third_person',actor_uuid=actor(owned)['actor_uuid'],offset=[1.7,1.5,-1.7],fov=70))
    assert owned['tick']==0
    mid=advance(100);assert actor(mid)['body']['air']==200 and actor(mid)['body']['submerged']
    damaged=advance(340);assert actor(damaged)['body']['air']==0 and actor(damaged)['health']<20
    p.view(lambda v:v['episode_id']==damaged['episode_id'] and v['tick']==340)
    result['underwater_screenshot']=p.capture('native-water-underwater')
    p.hold('space',.5);assert p.read()['tick']==340 and actor(p.read())['body']==actor(damaged)['body']
    p.keys.key('space',True)
    try:surface=advance(500)
    finally:p.keys.key('space',False)
    assert actor(surface)['body']['air']==300 and not actor(surface)['body']['submerged']
    p.view(lambda v:v['episode_id']==surface['episode_id'] and v['tick']==500)
    result['surface_screenshot']=p.capture('native-water-surface')
    result.update(status='PASS',world_uuid=surface['world_uuid'],episode_id=surface['episode_id'],
        states=[actor(s) for s in (mid,damaged,surface)])
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_GUI_OXYGEN_DROWNING_SPACE_SURFACE_FREEZE_PASS',flush=True)
except Exception as error:
    result.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(result,indent=2));p.close('native-water')
