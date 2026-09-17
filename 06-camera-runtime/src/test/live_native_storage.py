import json
import subprocess
import time
from pathlib import Path
from native_ready import wait_view
from storage_probe import StorageProbe
from storage_conflicts import exercise

p=StorageProbe();result={}
try:
    wait_view();p.keys.focus();p.click(500,400);time.sleep(.3);p.menu(0)
    p.wait(lambda s:s.get('lease') is not None);p.keys.tap('g')
    first=p.view();assert first['page']['total_items']==49
    p.button(1);second=p.view(lambda v:v['ready'] and v['page'].get('cursor')==45)
    assert first['page']['snapshot_id']==second['page']['snapshot_id']
    full=p.control_call('GetStorage')['items']
    assert first['page']['items']+second['page']['items']==full
    result['pages']=[first['page'],second['page']];p.button(0)
    p.view(lambda v:v['ready'] and v['page'].get('cursor')==0)
    sword='minecraft:iron_sword';planks='minecraft:oak_planks'
    p.slot(p.find(sword));state=p.apply();assert p.count(sword)==1
    held=next(a for a in state['actors'] if a['actor_uuid']==state['lease']['actor_uuid'])['inventory'][0]['stack']
    assert held==full[0];result['weapon']=held
    p.slot(p.find(sword,True),shift=True);p.apply();assert p.count(sword)==0
    assert p.control_call('GetStorage')['items'][-1]==held
    p.slot(p.find(planks));p.apply();assert p.count(planks)==1
    p.slot(p.find(planks),shift=True);p.apply();assert p.count(planks)==65
    p.slot(p.find(planks,True),shift=True);p.apply();assert p.count(planks)==1
    p.slot(p.find(planks,True));p.apply();assert p.count(planks)==0
    assert next(i['count'] for i in p.control_call('GetStorage')['items'] if i['item_id']==planks)==130
    result['stack_roundtrip']=130;exercise(p,result)
    p.keys.move(800,500);time.sleep(.3)
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',
        '/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/native-storage.png'],check=True)
    result['final_view']=p.view();result['events']=p.control_call('GetEvents')
    p.keys.tap('g');p.view(lambda v:not v['open']);time.sleep(.2)
    p.menu(2);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_STORAGE_PAGES_COMPONENTS_STACKS_COMPETITION_DISABLED_PASS')
finally:
    Path('fan-out/native-storage-result.json').write_text(json.dumps(result,indent=2));p.close('native-storage')
