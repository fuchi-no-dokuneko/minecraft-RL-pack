import json
from pathlib import Path
from trade_probe import TradeProbe

t=TradeProbe('a','trade-limits-trace');out={}
try:
    t.setup(wealth=1);t.step(1,[t.use('select_trade',trade_index=0)])
    before=t.screen();assert all(v['slot']!=2 for v in before['slots'])
    t.take();assert t.screen()==before
    t.step(1,[t.use('close_container')]);assert t.count('minecraft:emerald')==1 and t.count('minecraft:bread')==0
    out['insufficient_resources']=dict(before=before,after=t.actor('human_r'))
    t.setup();t.step(1,[t.use('select_trade',trade_index=0)])
    t.step(100,[dict(t.frame,move=dict(world_dx=-1,world_dz=0,jump=False,sprint=False,sneak=False))])
    assert t.screen()['type']=='minecraft:merchant'
    before=t.actor('human_r');tick=t.world['tick']
    result=t.step(1,[t.use('select_trade',trade_index=0)],code='OUT_OF_RANGE')
    t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
    t.step(1,[t.use('slot_click',slot=2,button=0,slot_action='PICKUP')],code='OUT_OF_RANGE')
    t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
    out.update(status='PASS',range_result=result)
    print('NATIVE_MERCHANT_RESOURCE_AND_DISTANCE_LIMITS_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/trade-limits-result.json').write_text(json.dumps(out,indent=2));t.close()
