import json,subprocess
from pathlib import Path
from trade_probe import TradeProbe

t=TradeProbe('a','trade-reload-trace');out={}
try:
    t.setup();t.step(1,[t.use('select_trade',trade_index=0)]);t.take()
    offers=t.screen()['merchant']['offers'];merchant=t.merchant
    t.step(1,[t.use('close_container')]);before=t.actor('human_r');world=t.world.copy()
    t.close();t=None;commands=[]
    for args in (['a','--stop'],['a','--port','25565','--composition','control']):
        cmd=['02-minecraft-runtime/start.sh',*args];r=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
        commands.append(dict(command=cmd,exit_code=r.returncode,stdout=r.stdout,stderr=r.stderr))
        assert r.returncode==0,commands
    t=TradeProbe('a','trade-reload-after-trace');after=t.actor('human_r')
    assert t.world['incarnation']==world['incarnation']+1 and t.world['episode_id']==world['episode_id']
    assert t.world['tick']==world['tick'] and after['inventory']==before['inventory']
    t.frame=t.acquire('human_r');t.merchant=merchant;t.open()
    assert t.screen()['merchant']['entity_uuid']==merchant['entity_uuid']
    assert t.screen()['merchant']['offers']==offers
    t.step(1,[t.use('select_trade',trade_index=1)]);t.take();t.step(1,[t.use('close_container')])
    assert t.count('minecraft:iron_sword')==1 and t.count('minecraft:emerald')==1
    out.update(status='PASS',before=before,after=t.actor('human_r'),offers=offers,merchant=merchant,commands=commands)
    print('NATIVE_MERCHANT_RELOAD_STOCK_INVENTORY_CONTINUATION_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/trade-reload-result.json').write_text(json.dumps(out,indent=2))
    if t:t.close()
