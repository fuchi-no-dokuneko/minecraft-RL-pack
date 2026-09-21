import json,time
from pathlib import Path
from uuid import uuid4
from brewing_probe import BrewingProbe

t=BrewingProbe('a','brewing-trace');out={'cases':[]};path=Path('fan-out/brewing-result.json')
try:
    for mode in ('SPRINT','FROZEN'):
        t.setup(mode);t.fill();assert t.screen()['brewing']==dict(brew_ticks=400,fuel=19)
        stages=[]
        for ingredient,potion,item_id in ((None,'awkward','potion'),('glistering_melon_slice','healing','potion'),
                                        ('gunpowder','healing','splash_potion')):
            if ingredient:t.insert(ingredient)
            start=t.screen();assert start['brewing']['brew_ticks']==400
            t.step(200);half=t.screen();tick=t.world['tick'];assert half['brewing']['brew_ticks']==200
            time.sleep(.6);t.call('Observe');assert t.world['tick']==tick and t.screen()==half
            t.step(199);assert t.screen()['brewing']['brew_ticks']==1 and t.slot(3)
            t.step(1);assert t.screen()['brewing']['brew_ticks']==0 and t.slot(3) is None
            for value in t.potions():
                assert value['item_id']=='minecraft:'+item_id and value['count']==1
                assert value['components']['minecraft:potion_contents']['potion']=='minecraft:'+potion
            stages.append(dict(start=start,half=half,complete=t.screen(),tick=t.world['tick']))
        assert t.screen()['brewing']['fuel']==17
        key=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[t.use('slot_click',slot=0,button=0,slot_action='QUICK_MOVE')])
        first=t.call('Step',args,request_id=key)
        for _ in range(2):assert t.call('Step',args,request_id=key)==first
        assert t.slot(0) is None and sum(v['stack']['count'] for v in t.actor('human_r')['inventory'] if v['stack']['item_id']=='minecraft:splash_potion')==1
        out['cases'].append(dict(mode=mode,stages=stages))
    assert [r['complete'] for r in out['cases'][0]['stages']]==[r['complete'] for r in out['cases'][1]['stages']]
    t.setup();t.fill(fuel=False);before=t.potions();t.step(500)
    assert t.screen()['brewing']==dict(brew_ticks=0,fuel=0) and t.potions()==before and t.slot(3)['count']==1
    t.call('Reset');t.open();assert t.screen()['brewing']==dict(brew_ticks=0,fuel=0)
    assert all(t.slot(i) is None for i in range(5))
    out['status']='PASS';print('NATIVE_BREWING_CHAIN_FUEL_FREEZE_BOUNDARY_RETRY_REPLAY_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
