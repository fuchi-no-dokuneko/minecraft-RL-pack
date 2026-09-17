import json,subprocess,time
from pathlib import Path
from native_ready import wait_view
from recipe_probe import RecipeProbe

p=RecipeProbe();result={};target=Path('fan-out/native-recipes-result.json')
try:
    wait_view()
    p.keys.focus();p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    camera=dict(camera_id='uat',mode='fixed',actor_uuid=state['lease']['actor_uuid'],
        pose=dict(x=.5,y=69,z=-15.5,yaw=0,pitch=50,fov=60,width=1920,height=1080))
    assert p.client.call(state,'SetCamera',camera,state['env_session_id'])['code']=='OK'
    time.sleep(.6)
    p.keys.tap('e');p.inventory()
    p.recipe('minecraft:oak_planks')
    result['single_grid']=p.screen();p.slot(0,shift=True)
    assert p.count('minecraft:oak_planks')==4 and p.count('minecraft:oak_log')==2
    p.recipe('minecraft:oak_planks',all=True)
    result['all_grid']=p.screen();p.slot(0,shift=True)
    assert p.count('minecraft:oak_planks')==12 and p.count('minecraft:oak_log')==0
    p.recipe('mc:tnt_cannon');result['tnt_grid']=p.screen()
    assert next(s['stack']['item_id'] for s in p.screen()['slots'] if s['slot']==0)=='mc:tnt_cannon'
    path='/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/native-recipe-book.png'
    time.sleep(.5);subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',path],check=True)
    p.slot(0,shift=True);assert p.count('mc:tnt_cannon')==1 and p.count('minecraft:tnt')==0 and p.count('minecraft:crossbow')==0
    p.keys.tap('e');p.inventory(False);p.step()
    result.update(status='PASS',screenshot=path,world_uuid=p.read()['world_uuid'],episode_id=p.read()['episode_id'],
        tick=p.read()['tick'],events=p.client.call(p.read(),'GetEvents'))
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_GUI_RECIPES_SINGLE_ALL_TNT_CRAFT_PASS',flush=True)
except Exception as error:
    result.update(status='FAIL',error=repr(error));raise
finally:
    target.write_text(json.dumps(result,indent=2));p.close('native-recipes')
