import json
from pathlib import Path
from uuid import uuid4
from live_session import LiveWorld
from recipe_fixture import reset,action,recipes,take,count

t=LiveWorld('b','recipes-native-trace');result=Path('fan-out/recipes-native-result.json')
try:
    frame=reset(t)
    assert recipes(t)['minecraft:oak_planks']['craftable']
    assert recipes(t)['mc:tnt_cannon']['craftable']
    before=t.actor('human_r');tick=t.world['tick']
    for recipe,code in [('mc:missing','RECIPE_UNKNOWN'),('minecraft:diamond_block','RECIPE_LOCKED')]:
        t.step(1,[action(t,frame,'fill_recipe',recipe_id=recipe,craft_all=False)],code=code)
        t.call('Observe');assert t.actor('human_r')==before and t.world['tick']==tick
    fill=action(t,frame,'fill_recipe',recipe_id='minecraft:oak_planks',craft_all=False)
    request_id=str(uuid4());args=dict(expected_tick=tick,n_ticks=1,actions=[fill])
    first=t.call('Step',args,request_id=request_id)
    for _ in range(2):assert t.call('Step',args,request_id=request_id)==first
    take(t,frame);assert count(t,'minecraft:oak_planks')==4 and count(t,'minecraft:oak_log')==2
    t.step(1,[action(t,frame,'fill_recipe',recipe_id='minecraft:oak_planks',craft_all=True)])
    take(t,frame);assert count(t,'minecraft:oak_planks')==12 and count(t,'minecraft:oak_log')==0
    before=t.actor('human_r');tick=t.world['tick']
    t.step(1,[action(t,frame,'fill_recipe',recipe_id='minecraft:oak_planks',craft_all=True)],code='INSUFFICIENT_RESOURCE')
    t.call('Observe');assert t.actor('human_r')==before and t.world['tick']==tick
    t.step(1,[action(t,frame,'fill_recipe',recipe_id='mc:tnt_cannon',craft_all=False)])
    take(t,frame);assert count(t,'mc:tnt_cannon')==1 and count(t,'minecraft:tnt')==0 and count(t,'minecraft:crossbow')==0
    events=t.call('GetEvents')['events']
    emitted=[e for e in events if e['event_type']=='PLAYER_INTERACT' and e['payload']['operation_id']=='fill_recipe']
    assert len(emitted)==3,emitted
    result.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
        tick=t.world['tick'],fill_events=emitted,inventory=t.actor('human_r')['inventory']),indent=2))
    print('NATIVE_RECIPE_UNLOCK_SINGLE_ALL_RETRY_REJECTIONS_TNT_PASS',flush=True)
except Exception as error:
    result.write_text(json.dumps(dict(status='FAIL',error=repr(error)),indent=2));raise
finally:t.close()
