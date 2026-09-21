import json,subprocess
from pathlib import Path
from enchant_probe import EnchantProbe

t=EnchantProbe('a','enchant-reload-trace');out={};path=Path('fan-out/enchant-reload-result.json')
try:
    t.setup();t.step(1,[t.use('screen_button',button=0)]);before=t.actor('human_r');world=t.world.copy()
    expected=[v['stack'] for v in before['player_screen']['slots'] if v['slot'] in (0,1)]
    assert len(expected)==2;out.update(before=before,world_before=world,expected=expected)
    t.close();t=None;commands=[]
    for args in (['a','--stop'],['a','--port','25565','--composition','control']):
        command=['02-minecraft-runtime/start.sh',*args]
        done=subprocess.run(command,capture_output=True,text=True,timeout=30)
        commands.append(dict(command=command,exit_code=done.returncode,stdout=done.stdout,stderr=done.stderr))
        assert done.returncode==0,commands
    t=EnchantProbe('a','enchant-reload-after-trace');after=t.actor('human_r')
    assert t.world['world_uuid']==world['world_uuid'] and t.world['incarnation']==world['incarnation']+1
    assert t.world['episode_id']==world['episode_id'] and t.world['tick']==world['tick']
    assert after['actor_uuid']==before['actor_uuid'] and after['body']['experience']==before['body']['experience']
    assert after['player_screen']['type']=='player'
    actual=[v['stack'] for v in after['player_screen']['slots']]
    assert sorted(actual,key=lambda v:v['item_id'])==sorted(expected,key=lambda v:v['item_id'])
    out.update(status='PASS',after=after,world_after=t.world,commands=commands)
    print('NATIVE_ENCHANT_OPEN_MENU_RELOAD_XP_ITEMS_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(out,indent=2))
    if t:t.close()
