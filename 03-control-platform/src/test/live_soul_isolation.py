import json,math
from pathlib import Path
from gameplay_probe import GameplayProbe

t=GameplayProbe('b','soul-isolation-trace');cases=[]
path=Path('fan-out/soul-isolation-result.json')
try:
    t.call('Reset',dict(scene='gameplay',config=dict(pickup_species=[],
        initial_soul_stones=[dict(x=.5,y=64.3,z=-12.5,count=5)]),
        actors=[dict(key='r',species='human_r',x=-3.5,z=-12.5)]))
    t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'));t.step(100)
    orb=next(e for e in t.entities() if 'soul_count' in e)
    cases.append(dict(name='ineligible_player',episode_id=t.world['episode_id'],
        passed=abs(orb['position'][0]-.5)<1e-6 and not orb['attraction']['eligible'],
        expected_x=.5,actual=orb))
    t.release_actors()
    for dx,dy,expected in ((6,8,True),(6,8.1,False),(0,10,True)):
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-4.5,z=-12.5)],
            config=dict(initial_soul_stones=[dict(x=-4.5+dx,y=64+dy,z=-12.5,count=1)])))
        region=dict(dimension_id='minecraft:overworld',xmin=-16,xmax=16,ymin=63,ymax=96,zmin=-16,zmax=16)
        records=t.call('GetRegionSnapshot',dict(region=region,fields=['living_entities']))['records']
        orb=next(e for e in records if 'soul_count' in e)
        cases.append(dict(name='3d_boundary',delta=[dx,dy,0],expected=expected,
            passed=orb['attraction']['eligible']==expected,actual=orb['attraction']))
    for count,ticks in ((81,100),(1,6001)):
        t.call('Reset',dict(scene='gameplay',config=dict(pickup_species=[],
            initial_soul_stones=[dict(x=.5,y=64.3,z=-12.5,count=1) for _ in range(count)]),
            actors=[dict(key='witch',species='witch_r',x=-12.5,z=-12.5)]))
        t.acquire();t.call('SetConfig',dict(mode='SPRINT'));initial=t.world['ground_souls']
        t.advance(ticks);actual=t.world['ground_souls']
        cases.append(dict(name='merging' if count>1 else 'expiry',episode_id=t.world['episode_id'],
            ticks=ticks,passed=initial==actual==count,expected=count,actual=actual,
            entities=[e for e in t.entities() if 'soul_count' in e]))
        t.release_actors()
    result=dict(status='PASS' if all(c['passed'] for c in cases) else 'FAIL',
        world_uuid=t.world['world_uuid'],cases=cases)
    path.write_text(json.dumps(result,indent=2))
    assert result['status']=='PASS',[(c['name'],c['passed']) for c in cases]
    print('NATIVE_SOUL_PLAYER_MERGE_EXPIRY_ISOLATION_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
