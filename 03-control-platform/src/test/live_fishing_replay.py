import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from fishing_fixture import reset,cast,fish,inventory
from boat_state import equal

t=GameplayProbe('b','fishing-replay-trace');cycles=[]
path=Path('fan-out/fishing-replay-result.json')
try:
    for mode in ('FROZEN','SPRINT','SPRINT'):
        f=reset(t);t.call('SetConfig',dict(mode=mode));cast(t,f);rows=[]
        while t.world['tick']<1200:
            bobber=fish(t);assert bobber,'BOBBER_REMOVED'
            state={k:v for k,v in bobber.items() if k not in ('entity_id','entity_uuid')}
            rows.append(dict(tick=t.world['tick'],bobber=state))
            if bobber['bite']:break
            t.step(10)
        assert fish(t)['bite'] and fish(t)['open_water'],fish(t)
        cast(t,f);assert fish(t) is None;t.step(80)
        items=inventory(t);loot=[s for s in items if s['item_id']!='minecraft:fishing_rod']
        assert sum(s['count'] for s in loot)==1,items
        cycles.append(dict(mode=mode,episode_id=t.world['episode_id'],rows=rows,inventory=items))
        t.release_actors()
    checks={f'cycle_{i}':dict(motion=equal(cycles[0]['rows'],cycle['rows']),
        loot=cycles[0]['inventory']==cycle['inventory']) for i,cycle in enumerate(cycles[1:],1)}
    assert all(all(c.values()) for c in checks.values()),checks
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cycles=cycles,checks=checks),indent=2))
    print('NATIVE_FISHING_PACED_SPRINT_THREE_REPLAYS_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cycles=cycles),indent=2));raise
finally:t.close()
