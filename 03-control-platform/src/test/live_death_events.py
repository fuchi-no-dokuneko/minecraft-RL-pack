import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from death_explosion_case import run as explosion
from death_reset_case import run as reset

t=GameplayProbe('b','death-events-trace');cases={}
path=Path('fan-out/death-events-result.json')
try:
    for probability in (0,1):
        cases[str(probability)]=explosion(t,probability)
        print('CREEPER_EXPLOSION_DEATH_DROP_PASS',probability,flush=True)
    cases['reset']=reset(t)
    result=dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases)
    print('NATIVE_DEATH_SPECIES_EXPLOSION_ADMIN_REMOVE_RETRY_PASS',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),cases=cases);raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
