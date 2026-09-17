import json
from pathlib import Path
from uuid import uuid4
from gameplay_probe import GameplayProbe
from castle_goal_fixture import KINDS,setup,push,inside

t=GameplayProbe('b','castle-goal-trace');cases=[];path=Path('fan-out/castle-goal-result.json')
try:
    for enabled in (True,False):
        for kind in KINDS:
            f=setup(t,kind)
            if not enabled:t.call('SetConfig',dict(enabled_species=[k for k in KINDS if k!=kind]))
            key=str(uuid4());args=dict(expected_tick=0,n_ticks=10,actions=[push(f)])
            result=t.call('Step',args,request_id=key);actor=t.actor(kind)
            row=dict(kind=kind,enabled=enabled,actor=actor,result=result,request_id=key);cases.append(row)
            assert inside(actor) and actor['life_state']=='ALIVE',actor
            if enabled:
                assert result['terminated'] and not result['truncated'] and result['end_reason']=='SUCCESS',result
                assert result['actual_ticks']<10 and result['reward_terms']['success']==20
                assert t.call('Step',args,request_id=key)==result
                t.step(1,code='EPISODE_FINISHED');tick=t.world['tick'];t.call('Observe');assert t.world['tick']==tick
            else:
                assert not result['terminated'] and result['actual_ticks']==10 and result['reward_terms']['success']==0,result
            t.release_actors()
    for kind,dead in [(k,False) for k in KINDS]+[('witch_r',True)]:
        before=t.world['episode_id'];actors=t.world['actors']
        result=t.call('Reset',dict(scene='castle_smoke',actors=[dict(key='target',species=kind,x=.5,z=-2.5 if dead else .5,dead=dead)]),code='SCENE_START_TERMINAL')
        t.call('Observe');assert t.world['episode_id']==before and t.world['actors']==actors
        cases.append(dict(kind=kind,initial_terminal=result))
    for kind,x,z in [('human_r',.5,.5),('witch_r',1,.5),('witch_r',.5,1)]:
        t.call('Reset',dict(scene='castle_smoke',actors=[dict(key='edge',species=kind,x=x,z=z)]))
        result=t.step(1);assert not result['terminated'] and result['reward_terms']['success']==0
        cases.append(dict(kind=kind,position=[x,64,z],valid_start=result))
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases),indent=2))
    print('FOUR_NATIVE_SPECIES_CASTLE_GATE_ENABLED_INITIAL_TERMINAL_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
