import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from refill_cases import basic
from refill_death import death

t=GameplayProbe('b','refill-boundaries-trace');cases=[];path=Path('fan-out/refill-boundaries-result.json')
try:
    for mode in ('SPRINT','PLAY'):
        cases.append(basic(t,mode));print('REFILL_BOUNDARIES',mode,flush=True)
    assert cases[0]['events']==cases[1]['events']
    for mode in ('FROZEN','SPRINT'):
        cases.append(death(t,mode));print('REFILL_DEATH_REVIVE',mode,flush=True)
    assert cases[2]['refill_ticks']==cases[3]['refill_ticks']
    assert cases[2]['death']['death_tick']==cases[3]['death']['death_tick']
    assert cases[2]['revive']['tick']==cases[3]['revive']['tick']
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases),indent=2))
    print('NATIVE_REFILL_PLAY_SPRINT_CAP_DEATH_REVIVE_FREEZE_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
