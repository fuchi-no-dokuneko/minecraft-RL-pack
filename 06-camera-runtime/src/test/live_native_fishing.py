import json,time
from pathlib import Path
from free_view_probe import FreeProbe
from native_ready import wait_view

p=FreeProbe();result={};path=Path('fan-out/native-fishing-result.json')
def actor(s):return next(a for a in s['actors'] if a['actor_uuid']==s['lease']['actor_uuid'])
def fish(s):return actor(s)['body'].get('fishing')
def step():
    tick=p.read()['tick'];p.keys.tap('F9');return p.wait(lambda s:s['tick']==tick+10)
try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    wait_view(world_uuid=instance['world_uuid'],incarnation=instance['incarnation'])
    p.keys.focus();p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    p.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=actor(state)['actor_uuid'],
        pose=dict(x=5.5,y=68,z=-8.5,yaw=180,pitch=40,fov=70,width=1920,height=1080)))
    time.sleep(.5);p.button(3);p.step();assert fish(p.read())
    state=p.read();time.sleep(.5);assert fish(p.read())==fish(state) and p.read()['tick']==state['tick']
    while not fish(state)['bite'] and state['tick']<1200:state=step()
    assert fish(state)['bite'] and fish(state)['open_water'],state
    point=fish(state)['position']
    p.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=actor(state)['actor_uuid'],
        pose=dict(x=point[0],y=point[1]+.3,z=point[2]+1,yaw=180,pitch=16.7,fov=45,width=1920,height=1080)))
    view=p.view(lambda v:v['episode_id']==state['episode_id'] and v['tick']==state['tick'] and v['camera_pose']['fov']==45)
    assert view['camera']['mode']=='fixed' and 'actor_uuid' not in view['camera']
    assert {a['actor_uuid'] for a in view['actors']}=={a['actor_uuid'] for a in state['actors']}
    assert len(view['fishing_applied'])==1,view
    rendered=view['fishing_applied'][0]
    assert rendered['entity_uuid']==fish(state)['entity_uuid'] and rendered['position']==point
    assert rendered['owner_entity_uuid']==actor(state)['entity_uuid']
    result['bite']=fish(state);result['screenshot']=p.capture('native-fishing-bite')
    p.button(3);p.step();assert fish(p.read()) is None
    for _ in range(8):state=step()
    inventory=actor(state)['inventory'];loot=[s for s in inventory if s['stack']['item_id']!='minecraft:fishing_rod']
    assert sum(s['stack']['count'] for s in loot)==1,inventory
    result.update(status='PASS',world_uuid=state['world_uuid'],episode_id=state['episode_id'],inventory=inventory,tick=state['tick'])
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_GUI_ROD_CAST_BITE_REEL_LOOT_FREEZE_PASS',flush=True)
except Exception as error:
    result.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(result,indent=2));p.close('native-fishing')
