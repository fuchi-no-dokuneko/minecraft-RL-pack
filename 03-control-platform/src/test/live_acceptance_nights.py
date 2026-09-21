import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from reset_probe import ResetProbe

class NightProbe(GameplayProbe):call=ResetProbe.call

t=NightProbe('b','acceptance-nights-trace');out={}
try:
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='witch',species='witch_r',x=-10.5,z=-14.5),
        dict(key='dead',species='zombie_r',x=10.5,z=-14.5,dead=True)],
        config=dict(day_minutes=1,night_minutes=[1,2],revive_cd_ticks=20,pickup_species=[],initial_potions=0)))
    t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    t.advance(20);assert t.world['actors'][1]['life_state']=='DEAD'
    assert t.world['deaths'][0]['schedule']=='WAIT_NIGHT';out['waiting']=t.world.copy()
    t.advance(1200);assert t.world['actors'][1]['life_index']==2
    out['revived']=t.world.copy();t.advance(9600);events=t.events()
    phases=[(e['tick'],e['payload']['phase']) for e in events if e['event_type']=='PHASE_CHANGED']
    assert phases==[(1200,'NIGHT'),(2400,'DAY'),(3600,'NIGHT'),(6000,'DAY'),(7200,'NIGHT'),(9600,'DAY')]
    revivals=[e for e in events if e['event_type']=='REVIVED'];assert len(revivals)==1 and revivals[0]['tick']==1200
    out.update(status='PASS',night_lengths=[1200,2400,2400],phases=phases,revivals=revivals,world=t.world.copy())
    print('G07_NATIVE_THREE_NIGHTS_AND_WAIT_NIGHT_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:t.close();Path('fan-out/acceptance-nights-result.json').write_text(json.dumps(out,indent=2))
