import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from revival_clock_cases import scheduled,potion
from revival_constraints import blocked,disabled

t=GameplayProbe('b','revival-clock-trace');cases={};path=Path('fan-out/revival-clock-result.json')
try:
    cases['night_cd']=scheduled(t,20,40)
    cases['wait_night']=scheduled(t,60,20)
    cases['potion_before_cd']=potion(t,30)
    cases['same_tick_race']=potion(t,36)
    cases['blocked_then_clear']=blocked(t)
    cases['disabled_then_enabled']=disabled(t)
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases),indent=2))
    print('NATIVE_NIGHT_REVIVE_CD_WAIT_POTION_RACE_BLOCKED_DISABLED_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
