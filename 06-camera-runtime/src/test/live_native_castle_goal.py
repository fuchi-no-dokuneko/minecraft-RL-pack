import json,time
from pathlib import Path
from free_view_probe import FreeProbe
from native_ready import wait_view

p=FreeProbe();path=Path('fan-out/native-castle-goal-result.json');result={}
try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    world=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=instance['world_uuid'],incarnation=instance['incarnation'],episode_id=world['episode_id'])
    p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    p.view(lambda v:v['camera']['mode']=='first_person' and v['episode_id']==state['episode_id'])
    before=state['tick'];p.button(3);time.sleep(.3);assert p.read()['tick']==before
    p.step();p.keys.tap('F9')
    state=p.wait(lambda s:s.get('receipt',{}).get('end_reason')=='SUCCESS')
    assert state['tick']==before+2 and state['receipt']['actual_ticks']==1,state
    assert state['receipt']['reward_terms']['success']==20 and 'SUCCESS' in state['feedback']
    target=next(a for a in state['actors'] if a['species']=='skeleton_r')
    assert 0<=target['position'][2]<1
    p.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=target['actor_uuid'],
        pose=dict(x=.5,y=67,z=-3,yaw=0,pitch=27,fov=50)))
    view=p.view(lambda v:v['tick']==state['tick'] and v['camera']['mode']=='fixed')
    time.sleep(.4);result['screenshot']=p.capture('native-castle-success')
    result.update(status='PASS',world_uuid=state['world_uuid'],episode_id=state['episode_id'],
        tick=state['tick'],receipt=state['receipt'],feedback=state['feedback'],target=target,view=view,
        events=p.call('GetEvents'))
    p.keys.tap('F7');rejected=p.wait(lambda s:s.get('receipt',{}).get('code')=='EPISODE_FINISHED')
    assert rejected['tick']==state['tick'] and rejected['receipt']['actual_ticks']==0
    assert rejected['feedback']=='EPISODE_FINISHED';result['terminal_rejection']=rejected['receipt']
    p.menu(1);released=p.wait(lambda s:not s.get('lease'));assert not released['receipt']
    print('NATIVE_LEVER_F7_F9_CASTLE_TERMINAL_FEEDBACK_PASS',flush=True)
except Exception as error:
    result.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(result,indent=2));p.close('native-castle-goal')
