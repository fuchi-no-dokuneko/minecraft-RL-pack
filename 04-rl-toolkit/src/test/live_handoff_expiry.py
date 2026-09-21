import json,time,httpx,warnings
from pathlib import Path
from mc_rl.env import CastleEnv
from handoff_fault import HandoffFault,clean

wid=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
report=dict(cases=[])
try:
    for operation in ('TransferActor','ReleaseEnvironment'):
        env=CastleEnv(wid,job_id='handoff-expiry');case=dict(operation=operation)
        report['cases'].append(case)
        try:
            env.reset(seed=11);env.step(2);episode=env.world['episode_id']
            env.original_call=env.client.call;fault=HandoffFault(env.client,operation,'after')
            try:env.handoff('expired-receiver')
            except httpx.ReadTimeout:pass
            else:raise AssertionError('Missing injected timeout')
            started=time.monotonic();deadline=started+12
            while True:
                state=env.client.call(env.world,'Observe');assert state['code']=='OK',state
                actor=state['observation']['actors'][0]
                if not actor['actor_session_id']:break
                assert time.monotonic()<deadline,'Lease did not expire'
                time.sleep(.25)
            case.update(wait_seconds=time.monotonic()-started,expired_observation=state['observation'])
            assert state['observation']['tick']==10 and state['observation']['episode_id']==episode
            try:env.handoff('expired-receiver')
            except RuntimeError as error:
                assert 'CONTROL_CONFLICT' in str(error);case['rejected']=str(error)
            else:raise AssertionError('Expired handoff returned a valid ticket')
        finally:
            with warnings.catch_warnings(record=True) as observed:
                warnings.simplefilter('always');clean(env)
                case['cleanup']=list(map(lambda w:str(w.message),observed))
        fresh=CastleEnv(wid,job_id='expiry-reset')
        try:
            obs,info=fresh.reset(seed=11)
            assert info['episode_id']!=episode and fresh.world['tick']==0
            assert fresh.observation_space.contains(obs)
            case.update(status='PASS',new_episode=info['episode_id'])
        finally:fresh.close()
    report['status']='PASS';print('EXPIRED_HANDOFF_REJECTED_AND_RESET_TWO_CASES_PASS',flush=True)
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/handoff-expiry-result.json').write_text(json.dumps(report,indent=2))
