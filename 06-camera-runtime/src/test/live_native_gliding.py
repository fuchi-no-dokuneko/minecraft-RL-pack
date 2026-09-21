import json,time,subprocess
from pathlib import Path
from native_probe import Probe
from native_ready import wait_view

p=Probe();out={}


def actor(state=None):return next(a for a in (state or p.read())['actors'] if a['species']=='human_r')


def capture(name):
    target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(target)],check=True);return str(target)


try:
    i=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    w=next(w for w in p.client.worlds() if w['world_uuid']==i['world_uuid'])
    wait_view(world_uuid=w['world_uuid'],incarnation=i['incarnation'],episode_id=w['episode_id'])
    p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    fixture=json.loads(Path('fan-out/native-flight-fixture.json').read_text())
    camera=next(r['args'] for r in fixture if r['operation']=='SetCamera')
    out['camera']=p.client.call(state,'SetCamera',camera,state['env_session_id'])
    assert out['camera']['code']=='OK';time.sleep(.5)
    p.keys.key('space',True);time.sleep(.2);state=p.step();p.keys.key('space',False)
    assert actor(state)['body']['can_glide'];time.sleep(.3)
    out['jump_image']=capture('native-glide-jump');tick=state['tick'];before=actor(state)
    p.keys.key('space',True);time.sleep(.3);p.keys.key('space',False)
    assert p.read()['tick']==tick and actor()==before
    state=p.step();assert actor(state)['body']['gliding'];out['gliding']=actor(state)
    time.sleep(.5);assert p.read()['tick']==state['tick'] and actor()==out['gliding']
    out['glide_image']=capture('native-glide-flight')
    for _ in range(8):
        state=p.step(10)
        if actor(state)['body']['on_ground']:break
    assert actor(state)['body']['on_ground'] and not actor(state)['body']['gliding']
    out['landed']=actor(state);p.menu(1);p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',world_uuid=w['world_uuid'],episode_id=w['episode_id'])
    print('NATIVE_GUI_SPACE_JUMP_ELYTRA_GLIDE_FREEZE_LANDING_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    p.keys.key('space',False);Path('fan-out/native-gliding-result.json').write_text(json.dumps(out,indent=2));p.close('native-gliding')
