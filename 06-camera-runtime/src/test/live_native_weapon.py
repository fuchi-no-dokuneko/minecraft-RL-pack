import json,time,subprocess
from pathlib import Path
from native_probe import Probe
from native_ready import wait_view
from weapon_probe import canonical
from boat_state import equal
from tnt_view_probe import native

p=Probe();out={}


def capture(name):
    target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(target)],check=True);return str(target)


try:
    i=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    w=next(w for w in p.client.worlds() if w['world_uuid']==i['world_uuid'])
    wait_view(world_uuid=w['world_uuid'],incarnation=i['incarnation'],episode_id=w['episode_id'])
    p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    fixture=json.loads(Path('fan-out/native-weapon-fixture.json').read_text())
    camera=next(r['args'] for r in fixture if r['operation']=='SetCamera')
    out['camera']=p.client.call(state,'SetCamera',camera,state['env_session_id']);assert out['camera']['code']=='OK'
    time.sleep(.4);out['before_image']=capture('native-weapon-before');tick=p.read()['tick']
    p.button(3);assert p.read()['tick']==tick
    state=p.step();out['flight_view']=native(p,state,1);time.sleep(.5)
    out['frozen_view']=native(p,state,1);out['flight_image']=capture('native-weapon-flight')
    state=p.step(10);events=p.client.call(state,'GetEvents',{},state['env_session_id'])['events']
    actual=canonical(events,state['actors']);program=json.loads(Path('fan-out/weapon-program-result.json').read_text())
    assert program['status']=='PASS' and equal(actual,program['canonical']),(actual,program)
    actor=next(a for a in state['actors'] if a['species']=='human_r')
    assert sum(v['stack']['count'] for v in actor['inventory'] if v['stack']['item_id']=='mc:tnt_cannon')==1
    out['impact_view']=native(p,state,0);out['impact_image']=capture('native-weapon-impact')
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',world_uuid=w['world_uuid'],episode_id=w['episode_id'],canonical=actual,events=events,actors=state['actors'])
    print('NATIVE_GUI_TNT_FROZEN_INPUT_PROGRAM_EVENT_DAMAGE_PARITY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/native-weapon-result.json').write_text(json.dumps(out,indent=2));p.close('native-weapon')
