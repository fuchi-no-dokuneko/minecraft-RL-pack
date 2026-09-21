import json,time,subprocess
from pathlib import Path
from inventory_probe import InventoryProbe
from native_ready import wait_view

p=InventoryProbe();out={};path=Path('fan-out/native-enchanting-result.json')


def capture(name):
    target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(target)],check=True)
    return str(target)


try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    world=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=world['world_uuid'],incarnation=instance['incarnation'],episode_id=world['episode_id'])
    p.menu(0);p.wait(lambda s:bool(s.get('lease')));p.button(3);p.step();p.inventory()
    assert p.screen()['type']=='minecraft:enchantment'
    for item in ('minecraft:iron_sword','minecraft:lapis_lazuli'):
        slot=next(v['slot'] for v in p.screen()['slots'] if v['stack']['item_id']==item)
        p.slot(slot,shift=True)
    before=p.screen();assert before['enchanting']['options'][0]['available'];view=p.inventory()
    p.keys.move(round((view['left']+114)*view['window_width']/view['screen_width']),
        round((view['top']+22)*view['window_height']/view['screen_height']))
    time.sleep(.3);out['before_image']=capture('native-enchant-options')
    tick=p.read()['tick'];p.button(1);time.sleep(.3)
    assert p.read()['tick']==tick and p.screen()==before
    p.step();after=p.wait(lambda s:p.screen(s)['enchanting']['lapis_count']==before['enchanting']['lapis_count']-1)
    after=p.screen(after);assert after['enchanting']['player_level']==before['enchanting']['player_level']-1
    item=next(v['stack'] for v in after['slots'] if v['slot']==0)
    assert item['components']['minecraft:enchantments']['levels']
    out['after_image']=capture('native-enchant-complete');p.slot(0,shift=True)
    p.keys.tap('Escape');p.inventory(False);p.step();p.menu(1);p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',world_uuid=world['world_uuid'],episode_id=world['episode_id'],before=before,after=after,item=item)
    print('NATIVE_GUI_ENCHANT_MOUSE_LAPIS_LEVEL_FREEZE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));p.close('native-enchanting')
