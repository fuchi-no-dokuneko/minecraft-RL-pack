import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from system_compare import difference

t=GameplayProbe('b','native-loot-replay-trace');runs=[]
try:
    for mode in ('FROZEN','SPRINT','SPRINT'):
        actors=[dict(key='watch',species='witch_r',x=14.5,z=12.5)]
        for i,x in enumerate((-12.5,-8.5,8.5,12.5)):
            actors.append(dict(key=f'dead-{i}',species='skeleton_r' if i%2 else 'zombie_r',x=x,z=-12.5,dead=True))
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(pickup_species=[])))
        t.call('SetConfig',dict(mode=mode))
        snapshots=[]
        for count in (0,10,90):
            if count:t.step(count)
            items=[]
            for e in t.entities():
                if 'item' in e:
                    items.append(dict(item=e['item'],position=e['position'],velocity=e['nbt']['Motion']))
            items.sort(key=lambda e:(e['position'],json.dumps(e['item'],sort_keys=True)))
            assert items,'FIXTURE_HAS_NO_NATIVE_LOOT'
            snapshots.append(items)
        runs.append(dict(mode=mode,snapshots=snapshots))
    for r in runs[1:]:
        d=difference(runs[0]['snapshots'],r['snapshots']);assert d is None,d
    Path('fan-out/native-loot-replay-result.json').write_text(json.dumps(dict(status='PASS',ticks=[0,10,100],runs=runs),indent=2))
    print('NATIVE_LOOT_ITEMS_COUNTS_AND_MOTION_REPLAY_PASS',len(runs[0]['snapshots'][0]),flush=True)
finally:t.close()
