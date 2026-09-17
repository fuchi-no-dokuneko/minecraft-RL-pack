import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from death_drop_cases import boundaries,second_life

t=GameplayProbe('b','death-drops-trace');path=Path('fan-out/death-drops-result.json')
path.unlink(missing_ok=True)
try:
    edge=boundaries(t);life=second_life(t)
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],boundaries=edge,second_life=life),indent=2))
    print('NATIVE_FOUR_SPECIES_DROP_BOUNDARIES_SECOND_LIFE_RETRY_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=str(error)),indent=2));raise
finally:t.close()
