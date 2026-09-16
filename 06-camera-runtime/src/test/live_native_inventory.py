import json
import subprocess
import time
from pathlib import Path
from inventory_probe import InventoryProbe
from native_ready import wait_view

p=InventoryProbe();result={}
try:
    wait_view();p.keys.focus();p.click(500,400);time.sleep(.3);p.menu(0)
    p.wait(lambda s:s.get('lease') is not None);p.keys.tap('e');p.inventory()
    for index in (36,1,37,2):p.slot(index)
    crafted=p.screen();output=next(s for s in crafted['slots'] if s['slot']==0)
    assert output['stack']['item_id']=='mc:tnt_cannon';result['crafting']=crafted
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',
        '/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/native-inventory-crafting.png'],check=True)
    p.slot(0,shift=True);p.slot(38,shift=True)
    equipped=p.screen();armor=next(s for s in equipped['slots'] if s['slot']==6)
    assert armor['stack']['components']['minecraft:damage']==4;result['equipped']=equipped
    assert sum(s['stack']['count'] for s in equipped['slots'] if s['stack']['item_id']=='mc:tnt_cannon')==1
    p.slot(6,shift=True);assert not any(s['slot']==6 for s in p.screen()['slots'])
    p.keys.tap('e');p.inventory(False);p.step()
    result['events']=p.client.call(p.read(),'GetEvents')
    assert any(e['event_type']=='PLAYER_INTERACT' for e in result['events']['events'])
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_INVENTORY_CRAFT_EQUIP_COMPONENTS_PASS')
finally:
    Path('fan-out/native-inventory-results.json').write_text(json.dumps(result,indent=2))
    p.close('native-inventory')
