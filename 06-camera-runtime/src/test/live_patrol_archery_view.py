import json, math, subprocess, time
from pathlib import Path
from patrol_ranged_fixture import RangedPatrol
from native_ready import wait_view

cache=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')
out=dict(cases=[])
try:
    for weapon in ('bow','crossbow'):
        t=RangedPatrol('b','native-patrol-'+weapon)
        try:
            t.prepare(weapon);t.call('SetConfig',dict(mode='FROZEN'))
            camera=dict(camera_id='uat',mode='fixed',pose=dict(
                x=-4.5,y=74,z=-15,yaw=0,pitch=math.degrees(math.atan2(9,2.5)),fov=68))
            t.call('SetCamera',camera)
            t.step(19 if weapon=='bow' else 59)
            case=dict(weapon=weapon,camera=camera,frames=[]);out['cases'].append(case)
            for stage in ('aim','hit'):
                if stage=='hit':t.step(10)
                wait_view(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
                    episode_id=t.world['episode_id'],tick=t.world['tick'])
                time.sleep(.4);path=cache/f'patrol-{weapon}-{stage}.png'
                subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(path)],check=True)
                view=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
                case['frames'].append(dict(stage=stage,image=str(path),view=view,
                    actor=t.actor('human_s'),target=t.actor('witch_r')))
            case['events']=t.events()
            assert any(e['event_type']=='DAMAGE' and e['payload'].get('source_actor_uuid')==
                t.actor('human_s')['actor_uuid'] for e in case['events'])
        finally:t.close()
    out['status']='PASS';print('NATIVE_PATROL_ARCHERY_CAPTURES_READY',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/patrol-archery-view.json').write_text(json.dumps(out,indent=2))
