import time
from uuid import uuid4
from furnace_fixture import reset,screen,slot,fuel
from recipe_fixture import action,recipes,count


def run(t,kind,ingredient,recipe,output,duration):
    f=reset(t,kind,ingredient);name='minecraft:'+recipe
    assert screen(t)['type']=='minecraft:'+kind
    assert recipes(t)[name]['craftable']
    before=screen(t);tick=t.world['tick']
    t.step(1,[action(t,f,'fill_recipe',recipe_id='minecraft:oak_planks',craft_all=False)],code='ACTION_UNSUPPORTED')
    t.call('Observe');assert screen(t)==before and t.world['tick']==tick
    request_id=str(uuid4());args=dict(expected_tick=tick,n_ticks=1,actions=[
        action(t,f,'fill_recipe',recipe_id=name,craft_all=True)])
    reply=t.call('Step',args,request_id=request_id)
    for _ in range(2):assert t.call('Step',args,request_id=request_id)==reply
    assert slot(t,0)['count']==2 and slot(t,2) is None
    assert not screen(t)['furnace']['burning']
    fuel(t,f);start=t.world['tick'];initial=screen(t)
    assert initial['furnace']['cook_ticks']==1 and initial['furnace']['total_cook_ticks']==duration
    t.step(duration//2-1);half=screen(t);tick=t.world['tick']
    time.sleep(.6);t.call('Observe');assert t.world['tick']==tick and screen(t)==half
    assert half['furnace']['cook_progress']==.5
    t.step(duration//2-1);assert screen(t)['furnace']['cook_ticks']==duration-1 and slot(t,2) is None
    t.step(1);first=screen(t);assert slot(t,2)['count']==1 and slot(t,0)['count']==1
    t.step(duration);second=screen(t)
    assert slot(t,0) is None and slot(t,2)['item_id']=='minecraft:'+output and slot(t,2)['count']==2
    assert slot(t,2).get('components',{})=={}
    t.step(1,[action(t,f,'slot_click',slot=2,button=0,slot_action='QUICK_MOVE')])
    assert count(t,'minecraft:'+output)==2 and count(t,'minecraft:'+ingredient)==0
    assert count(t,'minecraft:coal')==0 and slot(t,2) is None
    return dict(kind=kind,episode_id=t.world['episode_id'],fuel_tick=start,duration=duration,
        initial=initial,half=half,first=first,second=second,inventory=t.actor('human_r')['inventory'])
