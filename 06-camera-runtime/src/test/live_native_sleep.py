import json,time,subprocess
from pathlib import Path
from native_probe import Probe
from native_ready import wait_view

p=Probe();out={};path=Path('fan-out/native-sleep-result.json')


def actor(state=None):
    state=state or p.read()
    return next(a for a in state['actors'] if a['actor_uuid']==state['lease']['actor_uuid'])


def capture(name):
    target=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules')/(name+'.png')
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',str(target)],check=True)
    return str(target)


try:
    instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
    world=next(w for w in p.client.worlds() if w['world_uuid']==instance['world_uuid'])
    wait_view(world_uuid=world['world_uuid'],incarnation=instance['incarnation'],episode_id=world['episode_id'])
    p.menu(0);p.wait(lambda s:bool(s.get('lease')))
    before=actor();tick=p.read()['tick'];p.button(3);time.sleep(.3)
    assert p.read()['tick']==tick and actor()==before
    p.step();p.wait(lambda s:actor(s)['body']['sleep']['sleeping'])
    sleeping=actor();out['sleep_image']=capture('native-sleep-bed')
    p.keys.tap('Shift_L');time.sleep(.4);assert actor()==sleeping
    p.step();p.wait(lambda s:not actor(s)['body']['sleep']['sleeping'])
    awake=actor();assert awake['body']['sleep']['spawn_position']==[0,64,-11]
    out['awake_image']=capture('native-sleep-awake')
    p.menu(1);p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',world_uuid=world['world_uuid'],episode_id=world['episode_id'],sleeping=sleeping,awake=awake)
    print('NATIVE_GUI_BED_CLICK_SHIFT_WAKE_FREEZE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));p.close('native-sleep')
