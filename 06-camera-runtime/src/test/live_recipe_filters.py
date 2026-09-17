import json,time
from pathlib import Path
from recipe_filter_probe import FilterProbe
from native_ready import wait_view

p=FilterProbe();result={};path=Path('fan-out/recipe-filters-result.json')
try:
    instance=json.load(open('02-minecraft-runtime/data/b/instance.json'))
    world=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=world['world_uuid'],incarnation=instance['incarnation'],episode_id=world['episode_id'])
    p.menu(0);state=p.wait(lambda s:bool(s.get('lease')));p.keys.tap('e');view=p.inventory()
    assert all(r['category'] in ['building','equipment','redstone','misc'] for r in view['view']['recipes'])
    view=p.search('recipezzz');assert not view['recipe_panel']['recipe_ids']
    view=p.search('oak planks');assert view['recipe_panel']['recipe_ids']==['minecraft:oak_planks']
    result['search_image']=p.capture('native-recipe-search')
    view=p.filter_click(58);assert view['recipe_panel']['craftable_only']
    p.recipe('minecraft:oak_planks');p.slot(0,shift=True)
    assert p.count('minecraft:oak_log')==2 and p.count('minecraft:oak_planks')==4
    p.search('');view=p.filter_click(58);assert not view['recipe_panel']['craftable_only']
    for category in ['building','equipment','redstone','misc','all']:
        p.filter_click(42);view=p.panel(lambda r:r.get('category')==category)
        expected=[r['recipe_id'] for r in view['view']['recipes'] if category=='all' or r['category']==category]
        assert view['recipe_panel']['recipe_ids']==expected,(category,view)
    view=p.filter_click(58)
    assert view['recipe_panel']['recipe_ids']==[r['recipe_id'] for r in view['view']['recipes'] if r['craftable']]
    result['filtered_image']=p.capture('native-recipe-filtered')
    p.search('cannon');p.recipe('mc:tnt_cannon')
    result['cannon_image']=p.capture('native-recipe-cannon-filter')
    p.slot(0,shift=True);assert p.count('mc:tnt_cannon')==1
    p.keys.tap('Escape');p.inventory(False);p.step()
    result.update(status='PASS',world_uuid=world['world_uuid'],episode_id=world['episode_id'],filters=p.filters,
        final_screen=p.screen(),tick=p.read()['tick'])
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_RECIPE_SEARCH_CATEGORIES_CRAFTABLE_AND_CRAFT_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));p.close('recipe-filters')
