import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('03-control-platform/src/test').resolve()))
from revive_parity_case import options,summarize,native_template
from actor_env_probe import Probe,task

out=dict(cases=[]);env=None
try:
    for blocked in (True,False):
        env=Probe(task('witch_r',[{},native_template()],21),'gym-revive-parity-'+str(blocked),'b')
        env.reset(seed=11,options=options(blocked));before=env.world.copy()
        if blocked:
            actor=env.world['actors'][2]['actor_uuid']
            lease=env._call('AcquireActor',dict(actor_uuid=actor,controller_id='fixture'))
            env.leases.append(dict(actor_uuid=actor,actor_session_id=lease['actor_session_id']))
        env.step(1);events=env._call('GetEvents')['events']
        out['cases'].append(dict(summary=summarize(before,env.world,events,blocked),
            before=before,after=env.world.copy(),events=events))
        env.close();env=None
    out['status']='PASS';print('GYM_REVIVE_BLOCKED_AND_CLEAR_PARITY_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if env:env.close()
    Path('fan-out/gym-revive-parity-result.json').write_text(json.dumps(out,indent=2))
