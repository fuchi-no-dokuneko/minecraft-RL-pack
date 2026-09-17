import json
import time
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('b','human-age-quota');rows=[]
fields=('actor_uuid','entity_age','position','velocity','limb_animation','food','exhaustion','simulation_updates')
def selected():return [{k:a[k] for k in fields} for a in t.world['actors']]
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key=s,species=s,x=x,z=-12.5) for s,x in [('human_r',-2),('human_s',2)]]))
    first=selected();assert [a['entity_age'] for a in first]==[0,0],first
    time.sleep(2);t.call('Observe');assert selected()==first
    rows.append(dict(operation='FROZEN',wall_seconds=2,tick=t.world['tick'],actors=selected()))
    frame=t.acquire('human_r')
    for count in (1,10,100):
        before=t.world['tick'];t.step(count,[frame]);current=selected()
        assert t.world['tick']==before+count
        for a in current:assert a['entity_age']==a['simulation_updates']==t.world['tick'],a
        time.sleep(.3);t.call('Observe');assert selected()==current
        rows.append(dict(operation='Step',quota=count,tick=t.world['tick'],actors=current))
    t.step(10,[dict(frame,move=dict(world_dx=1,world_dz=0))])
    assert t.actor('human_r')['limb_animation']['speed']>0
    rows.append(dict(operation='Moving',tick=t.world['tick'],actors=selected()))
    t.call('Reset');assert all(a['entity_age']==0 and a['simulation_updates']==0 for a in t.world['actors'])
    print('HUMAN_R_S_FROZEN_AGE_STEP_1_10_100_RESET_PASS')
finally:
    Path('fan-out/human-age-quota-result.json').write_text(json.dumps(rows,indent=2));t.close()
