import json
from pathlib import Path
from live_session import LiveWorld
from recipe_fixture import action,recipes,take,count

t=LiveWorld('b','recipe-table-trace');path=Path('fan-out/recipe-table-result.json')
try:
    stock=[dict(item_id=i,count=n) for i,n in [('minecraft:oak_planks',3),('minecraft:stick',2)]]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],config=dict(
        initial_stock=stock,scene_blocks=[dict(block='minecraft:crafting_table',x=0,y=64,z=-11)])))
    f=t.acquire('human_r')
    for item in stock:t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=item)))])
    name='minecraft:wooden_pickaxe';assert name not in recipes(t)
    before=t.actor('human_r');tick=t.world['tick']
    t.step(1,[action(t,f,'fill_recipe',recipe_id=name,craft_all=False)],code='ACTION_UNSUPPORTED')
    t.call('Observe');assert t.actor('human_r')==before and t.world['tick']==tick
    t.step(1,[action(t,f,'interact_block',x=0,y=64,z=-11,face='NORTH')])
    screen=t.actor('human_r')['player_screen'];assert screen['type']=='minecraft:crafting' and screen['sync_id']>0
    assert recipes(t)[name]['craftable']
    t.step(1,[action(t,f,'fill_recipe',recipe_id=name,craft_all=False)])
    grid=t.actor('human_r')['player_screen'];take(t,f)
    assert count(t,name)==1 and count(t,'minecraft:oak_planks')==0 and count(t,'minecraft:stick')==0
    stale=action(t,f,'fill_recipe',recipe_id=name,craft_all=False)
    t.step(1,[action(t,f,'close_container')]);before=t.actor('human_r');tick=t.world['tick']
    t.step(1,[stale],code='STALE_SCREEN');t.call('Observe')
    assert t.actor('human_r')==before and t.world['tick']==tick
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],tick=tick,
        grid=grid,inventory=t.actor('human_r')['inventory']),indent=2));print('NATIVE_RECIPE_TABLE_SIZE_AND_STALE_SCREEN_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error)),indent=2));raise
finally:t.close()
