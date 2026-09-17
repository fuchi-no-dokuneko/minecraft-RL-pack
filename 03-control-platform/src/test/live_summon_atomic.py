import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from summon_atomic_fixture import run

t=GameplayProbe('b','summon-atomic-trace');cases=[];path=Path('fan-out/summon-atomic-result.json')
try:
    for name,spaces,enabled in [('open',None,None),('replay',None,None),('three_spaces',3,None),
        ('two_spaces',2,None),('no_space',0,None),('no_candidate',None,['witch_r']),
        ('only_zombies',None,['witch_r','zombie_r'])]:
        case=run(t,name,spaces,enabled);cases.append(case);print('SUMMON_CASE_PASS',name,flush=True)
    def sequence(case):return [(e['tick'],e['payload']['species'],e['payload']['position']) for e in case['spawn']]
    assert sequence(cases[0])==sequence(cases[1])
    assert all(e['payload']['species']=='zombie_r' for e in cases[-1]['spawn'])
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases),indent=2))
    print('NATIVE_SUMMON_ATOMIC_SPACE_CANDIDATE_RETRY_REPLAY_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
