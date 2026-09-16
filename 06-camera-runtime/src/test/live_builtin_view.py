import json,subprocess,time
from pathlib import Path
from gameplay_probe import GameplayProbe
from native_ready import wait_view

t=GameplayProbe('a','builtin-witch-view')
try:
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='witch',species='witch_r',x=-8.5,z=-12.5),
        dict(key='human',species='human_r',x=.5,z=-12.5)],config=dict(day_minutes=600,pickup_species=[])))
    t.acquire('human_r')
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=t.actor()['actor_uuid'],
        pose=dict(x=-4,y=69,z=-15.2,yaw=0,pitch=55,fov=70,width=1920,height=1080)))
    wait_view();t.call('SetConfig',dict(mode='SPRINT'))
    decision=None
    for _ in range(100):
        t.step(1)
        choices=[e for e in t.events() if e['event_type']=='BUILTIN_POTION_DECISION']
        if choices:decision=choices[0];break
    assert decision and decision['payload']['potion_kind']=='SUMMON'
    t.step(2);tick=t.world['tick'];deadline=time.monotonic()+20
    while time.monotonic()<deadline:
        view=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
        if view.get('tick')==tick and view.get('episode_id')==t.world['episode_id']:break
        time.sleep(.1)
    else:raise AssertionError('Native camera did not show the completed tick')
    time.sleep(.5)
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',
        '/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/native-builtin-witch.png'],check=True)
    t.step(35)
    hit=next(e for e in t.events() if e['event_type']=='POTION_HIT')
    assert hit['payload']['potion_kind']=='SUMMON' and hit['payload']['result']['count']==3
    print('NATIVE_BUILTIN_WITCH_CAMERA_AND_SUMMON_PASS',decision['tick'],hit['tick'])
finally:t.close()
