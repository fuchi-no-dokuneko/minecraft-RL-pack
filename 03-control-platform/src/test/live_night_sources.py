import json,math
from pathlib import Path
from gameplay_probe import GameplayProbe
from night_source_fixture import run

t=GameplayProbe('b','night-sources-trace');cases=[];path=Path('fan-out/night-sources-result.json')
try:
    for bonus in (0,1):
        cases.append(run(t,bonus));print('NATIVE_NIGHT_SOURCE_CASE',bonus,flush=True)
    for kind in ('arrow','blast'):
        a,b=[c[kind] for c in cases]
        assert a['tick']==b['tick'],(kind,a,b)
        assert a['payload']['position']==b['payload']['position']
        assert math.isclose(b['payload']['damage'],a['payload']['damage']+1,abs_tol=1e-6),(kind,a,b)
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases),indent=2))
    print('NATIVE_NIGHT_ARROW_EXPLOSION_ADD_ONCE_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
