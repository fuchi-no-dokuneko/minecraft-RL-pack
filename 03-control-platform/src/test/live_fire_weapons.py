import json
from pathlib import Path
from damage_probe import DamageProbe
from fire_weapon_cases import setup,check

t=DamageProbe('b','fire-weapons-trace');out={'cases':[]}
try:
    for ranged in (False,True):
        frame,target,weapon=setup(t,ranged);t.step(80)
        out['cases'].append(dict(ranged=ranged,result=check(t,frame,target,weapon)))
    out['status']='PASS';print('NATIVE_FIRE_ASPECT_FLAME_LAUNCH_WEAPON_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/fire-weapons-result.json').write_text(json.dumps(out,indent=2));t.close()
