import json,httpx
from pathlib import Path
from mc_rl.env import CastleEnv
from handoff_fault import HandoffFault,clean,pending_guards

wid=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
report=dict(cases=[])
try:
    for operation in ('TransferActor','ReleaseEnvironment','Observe'):
        for when in ('after','before'):
            env=CastleEnv(wid,job_id='handoff-fault');receiver=None
            case=dict(operation=operation,when=when);report['cases'].append(case)
            try:
                env.reset(seed=11);env.step(2)
                before=dict(env.world);old_actor=env.actor_session;old_env=env.session
                env.original_call=env.client.call;fault=HandoffFault(env.client,operation,when)
                case['calls']=fault.calls
                try:env.handoff('receiver')
                except httpx.ReadTimeout:pass
                else:raise AssertionError('Injected fault was hidden')
                assert fault.fired and not env.closed
                pending_guards(env)
                ticket=env.handoff('receiver');case['ticket']=ticket
                assert ticket['episode_id']==before['episode_id'] and ticket['tick']==10
                assert env.closed and ticket['actor_session_id']!=old_actor
                receiver=CastleEnv(wid,job_id='receiver')
                _,info=receiver.resume_episode(ticket['actor_uuid'],ticket['actor_session_id'],
                    episode_id=ticket['episode_id'],seed=11)
                assert info['tick']==10 and receiver.world['actors'][0]['position']==before['actors'][0]['position']
                assert receiver.world['visited_cells']==before['visited_cells']
                for actor,session in ((old_actor,receiver.session),(ticket['actor_session_id'],old_env)):
                    frame=dict(actor_uuid=ticket['actor_uuid'],actor_session_id=actor)
                    rejected=receiver.client.call(receiver.world,'Step',dict(expected_tick=10,n_ticks=1,actions=[frame]),session)
                    assert rejected['code']=='CONTROL_CONFLICT',rejected
                receiver.step(2);assert receiver.world['tick']==20
                for op in ('TransferActor','ReleaseEnvironment'):
                    calls=[c for c in fault.calls if c['operation']==op]
                    assert len({c['request_id'] for c in calls})==1 and calls[0]['request_id']
                    replies=[c['result'] for c in calls if 'result' in c]
                    assert all(r==replies[0] for r in replies)
                case['status']='PASS'
            finally:
                if receiver:receiver.close()
                clean(env)
    report['status']='PASS';print('INTERRUPTED_HANDOFF_SIX_NATIVE_CASES_PASS',flush=True)
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/handoff-fault-result.json').write_text(json.dumps(report,indent=2))
