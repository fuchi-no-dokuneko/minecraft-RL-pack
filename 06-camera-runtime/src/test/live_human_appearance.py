import argparse
import json
from pathlib import Path
import numpy as np
from resource_fixture import ResourceWorld,pose
from appearance_checks import metadata,frozen,moving

parser=argparse.ArgumentParser();parser.add_argument('--label',required=True);args=parser.parse_args()
t=ResourceWorld('a','human-appearance-'+args.label);rows=[];images={};waits=[];walk=None;stable=True
try:
    actors=[dict(key=s,species=s,x=x,z=-12.5,yaw=180) for s,x in [('human_r',-1.5),('human_s',2.5)]]
    for run in range(3):
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(day_minutes=600)))
        state=t.world['actors']
        for actor in state:
            kind=actor['species'];t.view('uat','vanilla',pose(actor['position'][0],65.3))
            rgb,frame=t.image('uat',f'human-{args.label}-{run}-{kind}')
            prior=images.setdefault(kind,rgb.copy());changed=int(np.count_nonzero(np.any(prior!=rgb,axis=2)))
            available=metadata(state,frame);stable=stable and changed==0 and available
            rows.append(dict(run=run,species=kind,actor_uuid=actor['actor_uuid'],entity_uuid=actor['entity_uuid'],
                episode_id=t.world['episode_id'],tick=t.world['tick'],changed_pixels=changed,frame=frame))
            if run==0:
                wait=frozen(t,kind,args.label,rgb);waits.append(wait);stable=stable and wait['changed_pixels']==0
    for kind in images:
        selected=[r for r in rows if r['species']==kind]
        assert len({r['actor_uuid'] for r in selected})==1
        assert len({r['entity_uuid'] for r in selected})==3
    walk=moving(t,args.label)
    print('HUMAN_RESET_RGB', 'PASS' if stable else 'FAIL',[(r['species'],r['run'],r['changed_pixels']) for r in rows])
finally:
    complete=len(rows)==6 and len(waits)==2 and walk is not None
    report=dict(status='PASS' if complete and stable else 'FAIL',stable=complete and stable,rows=rows,waits=waits,moving=walk)
    Path(f'fan-out/human-appearance-{args.label}.json').write_text(json.dumps(report,indent=2));t.close()
raise SystemExit(0 if stable else 1)
