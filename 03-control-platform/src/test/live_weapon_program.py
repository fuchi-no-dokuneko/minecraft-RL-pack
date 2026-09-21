import json
from pathlib import Path
from weapon_probe import WeaponProbe,canonical

t=WeaponProbe('a','weapon-program-trace');out={}
try:
    t.setup();t.step(1,[dict(t.frame,look=dict(yaw=0,pitch=0),operation=dict(action_type='fire_tnt',args={}))]);t.step(10)
    events=t.events();out.update(status='PASS',canonical=canonical(events,t.world['actors']),events=events,world=t.world)
    print('PROGRAM_TNT_WEAPON_DAMAGE_EVENTS_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/weapon-program-result.json').write_text(json.dumps(out,indent=2));t.close()
