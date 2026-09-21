import json,time,subprocess
from pathlib import Path
from inventory_probe import InventoryProbe
from native_ready import wait_view

p=InventoryProbe();out={};path=Path('fan-out/native-brewing-result.json')


def capture(name):
    target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(target)],check=True)
    return str(target)


try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    world=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=world['world_uuid'],incarnation=instance['incarnation'],episode_id=world['episode_id'])
    p.menu(0);p.wait(lambda s:bool(s.get('lease')));p.button(3);p.step();p.inventory()
    assert p.screen()['type']=='minecraft:brewing_stand'
    for item in ('potion','potion','potion','blaze_powder','nether_wart'):
        slot=next(v['slot'] for v in p.screen()['slots'] if v['slot']>=5 and v['stack']['item_id']=='minecraft:'+item)
        p.slot(slot,shift=True)
    assert p.screen()['brewing']==dict(brew_ticks=400,fuel=19)
    for _ in range(20):p.step(10)
    half=p.screen();tick=p.read()['tick'];time.sleep(.6)
    assert p.screen()==half and p.read()['tick']==tick and half['brewing']['brew_ticks']==200
    out['half_image']=capture('native-brewing-half')
    for _ in range(20):p.step(10)
    complete=p.screen();assert complete['brewing']==dict(brew_ticks=0,fuel=19)
    assert all(v['stack']['components']['minecraft:potion_contents']['potion']=='minecraft:awkward'
        for v in complete['slots'] if v['slot']<3)
    out['complete_image']=capture('native-brewing-complete')
    for i in range(3):p.slot(i,shift=True)
    p.keys.tap('Escape');p.inventory(False);p.step();p.menu(1);p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',world_uuid=world['world_uuid'],episode_id=world['episode_id'],half=half,complete=complete)
    print('NATIVE_GUI_BREWING_MOUSE_FUEL_PROGRESS_FREEZE_OUTPUT_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));p.close('native-brewing')
