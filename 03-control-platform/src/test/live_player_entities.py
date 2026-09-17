import json,time
from pathlib import Path
from uuid import uuid4
from gameplay_probe import GameplayProbe
from boat_fixture import reset,act

t=GameplayProbe('b','player-entities-trace');path=Path('fan-out/player-entities-result.json');rows={}
try:
    f,boat=reset(t);identity=boat['entity_uuid'];before=t.actor('human_r');tick=t.world['tick']
    for op,args,code in [('interact_entity',dict(entity_uuid=str(uuid4())),'ENTITY_UNKNOWN'),
        ('interact_entity',dict(entity_uuid=t.actor('human_s')['entity_uuid']),'OUT_OF_RANGE'),
        ('dismount',{},'ACTION_UNSUPPORTED')]:
        t.step(1,[act(f,op,**args)],code=code);t.call('Observe')
        assert t.actor('human_r')==before and t.world['tick']==tick
    args=dict(expected_tick=tick,n_ticks=1,actions=[act(f,'interact_entity',entity_uuid=identity)])
    request=str(uuid4());first=t.call('Step',args,request_id=request)
    for _ in range(2):assert t.call('Step',args,request_id=request)==first
    assert t.actor('human_r')['vehicle_uuid']==identity
    rows['mounted']=t.actor('human_r');position=next(e['position'] for e in t.entities() if e['entity_uuid']==identity)
    time.sleep(1);t.call('Observe');assert t.actor('human_r')==rows['mounted']
    assert next(e['position'] for e in t.entities() if e['entity_uuid']==identity)==position
    t.step(10);assert t.actor('human_r')['vehicle_uuid']==identity
    t.step(1,[act(f,'dismount')]);assert t.actor('human_r').get('vehicle_uuid') is None
    rows['dismounted']=t.actor('human_r')
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=dict(item_id='minecraft:iron_sword',count=1))))])
    t.step(10);tick=t.world['tick']
    t.step(1,[act(f,'attack_entity',entity_uuid=identity)],code='COOLDOWN');assert t.world['tick']==tick
    t.step(10);t.step(1,[act(f,'attack_entity',entity_uuid=identity)])
    assert all(e['entity_uuid']!=identity for e in t.entities())
    count=sum(e['item']['count'] for e in t.entities() if e.get('item',{}).get('item_id')=='minecraft:oak_boat')
    count+=sum(s['stack']['count'] for s in t.actor('human_r')['inventory'] if s['stack']['item_id']=='minecraft:oak_boat')
    assert count==1,count
    events=t.events();mounts=[e for e in events if e['event_type']=='PLAYER_INTERACT' and e['payload']['operation_id']=='interact_entity']
    assert len(mounts)==1
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],tick=t.world['tick'],
        boat=boat,rows=rows,boat_items=count,mount_events=mounts),indent=2));print('NATIVE_BOAT_MOUNT_FREEZE_DISMOUNT_ATTACK_RETRY_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),rows=rows),indent=2));raise
finally:t.close()
