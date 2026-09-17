import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from spawn_overlap_cases import ownership,overflow
from spawn_replay_case import run

t=GameplayProbe('b','spawn-boundaries-trace');cases={}
path=Path('fan-out/spawn-boundaries-result.json')
try:
    cases['ownership']=ownership(t);print('SPAWN_OVERLAP_HALF_OPEN_PRIORITY_PASS',flush=True)
    cases['overflow']=overflow(t);print('SUMMON_OVER_CAP_NATURAL_GATE_PASS',flush=True)
    for mode in ('SPRINT','PLAY'):
        cases[mode]=run(t,mode);print('SPAWN_RATE_EXPIRY_PASS',mode,flush=True)
    assert cases['SPRINT']['sequence']==cases['PLAY']['sequence'],'SPAWN_REPLAY_DIFFERENCE'
    result=dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases)
    print('NATIVE_SPAWN_BOUNDARIES_RATE_PLAY_SPRINT_PASS',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),cases=cases);raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
