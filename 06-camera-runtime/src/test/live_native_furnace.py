import json,time
from pathlib import Path
from recipe_filter_probe import FilterProbe
from native_ready import wait_view

p=FilterProbe();result={};path=Path('fan-out/native-furnace-result.json')
try:
    instance=json.load(open('02-minecraft-runtime/data/b/instance.json'))
    world=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=world['world_uuid'],incarnation=instance['incarnation'],episode_id=world['episode_id'])
    p.menu(0);p.wait(lambda s:bool(s.get('lease')));time.sleep(.3)
    p.button(3);p.step();view=p.inventory()
    assert p.screen()['type']=='minecraft:furnace',p.screen()
    for category in ['food','blocks','misc','all']:
        p.filter_click(42);view=p.panel(lambda r:r.get('category')==category)
        expected=[r['recipe_id'] for r in view['view']['recipes'] if category=='all' or r['category']==category]
        assert view['recipe_panel']['recipe_ids']==expected
    p.search('iron');p.filter_click(58)
    p.recipe('minecraft:iron_ingot_from_smelting_raw_iron',all=True)
    result['filled']=p.screen();assert next(s['stack']['count'] for s in p.screen()['slots'] if s['slot']==0)==2
    fuel=next(s['slot'] for s in p.screen()['slots'] if s['stack']['item_id']=='minecraft:coal')
    p.slot(fuel,shift=True);start=p.read()['tick']
    assert p.screen()['furnace']['cook_ticks']==1
    for _ in range(9):p.step(10)
    for _ in range(9):p.step()
    p.wait(lambda s:p.screen(s)['furnace']['cook_ticks']==100)
    result['half']=p.screen();tick=p.read()['tick'];time.sleep(.6)
    assert p.screen()==result['half'] and p.read()['tick']==tick
    result['half_image']=p.capture('native-furnace-half')
    for _ in range(10):p.step(10)
    p.wait(lambda s:any(v['slot']==2 for v in p.screen(s)['slots']))
    result['first_output']=p.screen();result['output_image']=p.capture('native-furnace-output')
    p.slot(2,shift=True);assert p.count('minecraft:iron_ingot')==1
    p.keys.tap('Escape');p.inventory(False);p.step()
    result.update(status='PASS',world_uuid=world['world_uuid'],episode_id=world['episode_id'],fuel_tick=start,tick=p.read()['tick'])
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_FURNACE_MOUSE_RECIPE_FUEL_PROGRESS_AND_OUTPUT_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));p.close('native-furnace')
