import json,subprocess
from pathlib import Path
from brewing_probe import BrewingProbe

t=BrewingProbe('a','brewing-reload-trace');out={};path=Path('fan-out/brewing-reload-result.json')
try:
    t.setup();t.fill();t.step(200);before=t.screen();world=t.world.copy()
    assert before['brewing']['brew_ticks']==200
    t.close();t=None;commands=[]
    for args in (['a','--stop'],['a','--port','25565','--composition','control']):
        command=['02-minecraft-runtime/start.sh',*args]
        r=subprocess.run(command,capture_output=True,text=True,timeout=40)
        commands.append(dict(command=command,exit_code=r.returncode,stdout=r.stdout,stderr=r.stderr))
        assert r.returncode==0,commands
    t=BrewingProbe('a','brewing-reload-after-trace');t.frame=t.acquire('human_r')
    assert t.world['world_uuid']==world['world_uuid'] and t.world['incarnation']==world['incarnation']+1
    assert t.world['episode_id']==world['episode_id'] and t.world['tick']==world['tick']
    t.open();after=t.screen();assert after['brewing']==dict(brew_ticks=199,fuel=19)
    assert after['slots']==before['slots'];t.step(199)
    assert t.screen()['brewing']==dict(brew_ticks=0,fuel=19) and t.slot(3) is None
    for potion in t.potions():assert potion['components']['minecraft:potion_contents']['potion']=='minecraft:awkward'
    out.update(status='PASS',before=before,after=after,complete=t.screen(),world_before=world,
        world_after=t.world,commands=commands)
    print('NATIVE_BREWING_MID_CYCLE_RELOAD_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(out,indent=2))
    if t:t.close()
