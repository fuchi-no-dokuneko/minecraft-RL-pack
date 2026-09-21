import json
from pathlib import Path
from live_session import LiveWorld
from furnace_fixture import CASES
from furnace_case import run

t=LiveWorld('b','furnaces-trace');result={};path=Path('fan-out/furnaces-result.json')
try:
    result['cases']=[]
    for case in CASES:result['cases'].append(run(t,*case))
    result.update(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'])
    print('NATIVE_FURNACE_BLAST_SMOKER_RECIPE_FUEL_FREEZE_BOUNDARIES_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
