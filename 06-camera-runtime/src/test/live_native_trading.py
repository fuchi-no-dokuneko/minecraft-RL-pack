import json,time,subprocess
from pathlib import Path
from inventory_probe import InventoryProbe
from native_ready import wait_view

p=InventoryProbe();out={}


def capture(name):
    target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(target)],check=True);return str(target)


def choose(index):
    v=p.inventory();p.keys.move(round((v['left']+52)*v['window_width']/v['screen_width']),
        round((v['top']+26+20*index)*v['window_height']/v['screen_height']))
    p.button(1)


try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    w=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=w['world_uuid'],incarnation=instance['incarnation'],episode_id=w['episode_id'])
    p.menu(0);p.wait(lambda s:bool(s.get('lease')));p.button(3);p.step();p.inventory()
    assert p.screen()['type']=='minecraft:merchant'
    before=p.screen();tick=p.read()['tick'];choose(0);time.sleep(.3)
    assert p.read()['tick']==tick and p.screen()==before
    p.step();out['offers_image']=capture('native-trade-offers');p.slot(2,shift=True)
    assert p.screen()['merchant']['offers'][0]['uses']==2
    choose(1);p.step();p.slot(2,shift=True)
    final=p.screen();assert [r['uses'] for r in final['merchant']['offers']]==[2,1]
    out['complete_image']=capture('native-trade-complete')
    p.keys.tap('Escape');p.inventory(False);p.step()
    actor=next(a for a in p.read()['actors'] if a['species']=='human_r')
    counts={i:sum(v['stack']['count'] for v in actor['inventory'] if v['stack']['item_id']=='minecraft:'+i)
        for i in ('emerald','wheat','bread','iron_sword')}
    assert counts==dict(emerald=1,wheat=4,bread=6,iron_sword=1)
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',world_uuid=w['world_uuid'],episode_id=w['episode_id'],before=before,after=final,counts=counts)
    print('NATIVE_GUI_MERCHANT_CLICK_COST_STOCK_FREEZE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/native-trading-result.json').write_text(json.dumps(out,indent=2));p.close('native-trading')
