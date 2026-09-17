import json
from pathlib import Path
from occupancy_trial import OccupancyTrial
from occupancy_cases import explore,death_reset

t=OccupancyTrial('b','occupancy-matrix-trace');path=Path('fan-out/occupancy-matrix-result.json')
path.unlink(missing_ok=True)
try:
    travel=explore(t);life=death_reset(t)
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],
        travel=travel,life=life),indent=2))
    print('NATIVE_OCCUPANCY_EXPLORE_REVISIT_DEATH_RESET_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=str(error)),indent=2));raise
finally:t.close()
