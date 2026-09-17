import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from boat_fixture import act

t=GameplayProbe('b','armor-interaction-trace');path=Path('fan-out/armor-interaction-result.json');rows=[]
try:
    stand=dict(item_id='minecraft:armor_stand',count=1)
    armor=dict(item_id='minecraft:iron_chestplate',count=1,components={'minecraft:damage':4})
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],config=dict(initial_stock=[stand,armor])))
    f=t.acquire('human_r')
    for item in (stand,armor):t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=item)))])
    t.step(1,[act(f,'interact_block',x=0,y=63,z=-10,face='UP')])
    target=next(e for e in t.entities() if e.get('entity_type')=='minecraft:armor_stand')
    t.step(1,[act(f,'select_slot',slot=1)])
    hit=dict(entity_uuid=target['entity_uuid'],hit=dict(x=0,y=1.3,z=0))
    t.step(1,[act(f,'interact_entity',**hit)])
    equipped=next(e for e in t.entities() if e['entity_uuid']==target['entity_uuid']);rows.append(equipped)
    assert equipped['equipment']['chest']['item_id']==armor['item_id'] and equipped['equipment']['chest']['components']['minecraft:damage']==4
    assert not any(s['stack']['item_id']==armor['item_id'] for s in t.actor('human_r')['inventory'])
    t.step(1,[act(f,'interact_entity',**hit)])
    empty=next(e for e in t.entities() if e['entity_uuid']==target['entity_uuid']);rows.append(empty)
    assert 'chest' not in empty['equipment']
    returned=next(s['stack'] for s in t.actor('human_r')['inventory'] if s['stack']['item_id']==armor['item_id'])
    assert returned['count']==1 and returned['components']['minecraft:damage']==4
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],tick=t.world['tick'],rows=rows,returned=returned),indent=2))
    print('NATIVE_ARMOR_STAND_INTERACT_AT_EQUIP_REMOVE_COMPONENTS_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),rows=rows),indent=2));raise
finally:t.close()
