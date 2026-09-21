import json,sys
from pathlib import Path
from patrol_fixture import PatrolWorld

t=PatrolWorld(sys.argv[1] if len(sys.argv)>1 else 'a','patrol-water-trace');out=dict(states=[])
try:
    blocks=[dict(x=x,y=y,z=z,block='minecraft:glass')
        for x in range(-12,1) for y in range(64,68) for z in (-14,-12)]
    blocks += [dict(x=x,y=y,z=-13,block='minecraft:glass') for x in (-12,0) for y in range(64,68)]
    blocks += [dict(x=x,y=y,z=-13,block='minecraft:water') for x in range(-8,-4) for y in (62,63)]
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='r',species='human_r',x=10,z=-14),dict(key='s',species='human_s',x=-10.5,z=-12.5)],
        config=dict(scene_blocks=blocks)))
    t.call('SetConfig',dict(mode='SPRINT'));r=t.acquire('human_r')
    t.patrol(r,[(-2.5,-12.5)],False,0)
    for _ in range(40):
        t.step(10);actor=t.actor('human_s');out['states'].append(dict(tick=t.world['tick'],actor=actor))
        if actor['patrol']['path_status']=='COMPLETE':break
    assert any(s['actor']['position'][1]<63.999 for s in out['states']),'No native water entry'
    assert actor['patrol']['path_status']=='COMPLETE',actor['patrol']
    assert actor['life_state']=='ALIVE' and abs(actor['position'][0]+2.5)<.35
    out.update(status='PASS',arrival_tick=t.world['tick'],final=actor)
    print('HUMAN_S_TWO_BLOCK_WATER_PATROL_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/patrol-water-result.json').write_text(json.dumps(out,indent=2));t.close()
