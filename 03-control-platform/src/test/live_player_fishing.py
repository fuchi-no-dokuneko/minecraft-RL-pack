import json,time
from pathlib import Path
from uuid import uuid4
from gameplay_probe import GameplayProbe
from fishing_fixture import reset,fish,inventory
from boat_fixture import act

t=GameplayProbe('b','player-fishing-trace');result={};rows=[]
try:
    f=reset(t);request=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[act(f,'use_item')])
    first=t.call('Step',args,request_id=request)
    for _ in range(2):assert t.call('Step',args,request_id=request)==first
    assert fish(t);tick=t.world['tick'];state=fish(t);time.sleep(.5);t.call('Observe')
    assert t.world['tick']==tick and fish(t)==state
    while t.world['tick']<1200:
        rows.append(dict(tick=t.world['tick'],fishing=fish(t)))
        assert fish(t),'BOBBER_REMOVED'
        if fish(t)['bite']:break
        t.step(10)
    assert fish(t)['bite'] and fish(t)['open_water'],fish(t)
    caught=fish(t);before=inventory(t);request=str(uuid4())
    args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[act(f,'use_item')])
    first=t.call('Step',args,request_id=request)
    for _ in range(2):assert t.call('Step',args,request_id=request)==first
    assert fish(t) is None
    t.step(80);after=inventory(t)
    loot=[s for s in after if s['item_id']!='minecraft:fishing_rod'];assert sum(s['count'] for s in loot)==1,after
    rod=next(s for s in after if s['item_id']=='minecraft:fishing_rod')
    assert rod['components']['minecraft:damage']==1,rod
    events=[e for e in t.events() if e['event_type']=='PLAYER_INTERACT' and e['payload']['operation_id']=='use_item']
    assert len(events)==2,events
    result=dict(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
        rows=rows,caught=caught,inventory_before=before,inventory_after=after,events=events)
    print('NATIVE_FISH_CAST_BITE_REEL_LOOT_DURABILITY_RETRY_FREEZE_PASS',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),rows=rows);raise
finally:
    Path('fan-out/player-fishing-result.json').write_text(json.dumps(result,indent=2));t.close()
