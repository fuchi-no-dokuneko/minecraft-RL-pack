import json,time
from pathlib import Path
from uuid import uuid4
from trade_probe import TradeProbe

t=TradeProbe('a','trading-trace');out={'cases':[]}


def retry(frame):
    key=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[frame])
    first=t.call('Step',args,request_id=key)
    for _ in range(2):assert t.call('Step',args,request_id=key)==first
    assert len([e for e in t.events() if e['event_type']=='PLAYER_INTERACT' and e['payload'].get('request_id')==key])==1


def reject(frame,code):
    before=t.actor('human_r');tick=t.world['tick'];t.step(1,[frame],code=code)
    t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before


try:
    for mode in ('SPRINT','FROZEN'):
        t.setup(mode);assert len(t.screen()['merchant']['offers'])==2
        reject(t.use('select_trade',trade_index=2),'CONFIG_INVALID')
        retry(t.use('select_trade',trade_index=0))
        before=t.screen();tick=t.world['tick'];time.sleep(.5);t.call('Observe')
        assert t.world['tick']==tick and t.screen()==before
        retry(t.use('slot_click',slot=2,button=0,slot_action='PICKUP'))
        assert t.screen()['cursor']['count']==3 and t.screen()['merchant']['offers'][0]['uses']==1
        t.step(1,[t.use('slot_click',slot=3,button=0,slot_action='PICKUP')]);t.take()
        assert t.count('minecraft:bread')==6 and t.screen()['merchant']['offers'][0]['disabled']
        t.take();assert t.count('minecraft:bread')==6
        t.step(1,[t.use('select_trade',trade_index=1)]);t.take()
        offers=t.screen()['merchant']['offers'];assert [r['uses'] for r in offers]==[2,1]
        stale=t.use('select_trade',trade_index=0);t.step(1,[t.use('close_container')])
        reject(stale,'STALE_SCREEN');reject(t.use('select_trade',trade_index=0),'ACTION_UNSUPPORTED')
        counts={i:t.count('minecraft:'+i) for i in ('emerald','wheat','bread','iron_sword')}
        assert counts==dict(emerald=1,wheat=4,bread=6,iron_sword=1)
        sword=next(s['stack'] for s in t.actor('human_r')['inventory'] if s['stack']['item_id']=='minecraft:iron_sword')
        assert sword['components']['minecraft:damage']==3
        assert sword['components']['minecraft:enchantments']['levels']['minecraft:unbreaking']==1
        out['cases'].append(dict(mode=mode,counts=counts,offers=offers,sword=sword))
    assert out['cases'][0]['counts']==out['cases'][1]['counts']
    t.call('Reset');assert t.actor('human_r')['inventory']==[]
    out['status']='PASS';print('NATIVE_TRADING_COST_STOCK_COMPONENTS_RETRY_FREEZE_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/trading-result.json').write_text(json.dumps(out,indent=2));t.close()
