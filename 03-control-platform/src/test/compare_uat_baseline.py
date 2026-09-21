import json
from pathlib import Path


old='example-mvp/evidence/'
paths=dict(archive=old+'closure/fresh-result.json',old_input=old+'controls/native-input-result-1788970558459660463.json',
    lifecycle='fan-out/lifecycle-result.json',keys='fan-out/native-keyboard-states.json',
    human='fan-out/native-human-states.json',key_events='fan-out/native-keyboard-events.json',
    human_events='fan-out/native-human-events.json',handoff='fan-out/native-human-handoff.json',
    clock='fan-out/driver-trace-result.json',camera='fan-out/rgb-summary.json')
d={k:json.loads(Path(p).read_text()) for k,p in paths.items()}
assert d['archive']['execution_checks_passed'] and d['archive']['native_retest']['pass']
assert all(c['exit_code']==0 for c in d['archive']['native_retest']['commands'])
assert d['old_input']['pass'] and d['lifecycle']['status']=='PASS'
def actors(rows,species):return [a for r in rows for a in r.get('actors',[]) if a['species']==species]
witch=actors(d['keys'],'witch_r');human=actors(d['human'],'human_r')
types={e['event_type'] for e in d['human_events']['events']}
new=dict(move=len({tuple(a['position']) for a in witch})>1,
    aim=len({a['yaw'] for a in witch})>1,
    jump=max(a['position'][1] for a in human)-min(a['position'][1] for a in human)>.1,
    attack='PLAYER_ATTACK' in types,shoot='TNT_FIRED' in types,
    ability=any(e['event_type']=='POTION_THROW' for e in d['key_events']['events']),
    release=d['handoff']['rejected']['code']=='CONTROL_CONFLICT' and d['handoff']['accepted']['code']=='OK')
assert set(d['old_input']['actions'])==set(new) and all(new.values())
assert d['clock']['status']=='PASS' and d['clock']['frozen_wall_seconds']>=5
assert len({v['mode'] for v in d['camera']})==6 and all(v['shape']==[256,256,3] for v in d['camera'])
out=dict(status='PASS',method='Historical archived native execution compared with executed numbered-module cases; archived launcher not rerun',
    startup='Archived clean-build/native-login commands and current two-world READY lifecycle both passed',
    controls=[dict(action=k,archived=True,current=v) for k,v in new.items()],
    clock='Current native frozen interval exceeds five seconds',camera_modes=6,evidence=paths,
    scope='Startup and shared basic native inputs only; no old-path compatibility or full vanilla-player parity claim')
Path('fan-out/uat-continuity-result.json').write_text(json.dumps(out,indent=2));print('RECORDED_UAT_BASELINE_CURRENT_NATIVE_CONTINUITY_PASS')
