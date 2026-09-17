import json
from pathlib import Path
import torch
from mc_rl.env import CastleEnv
from mc_rl.models import SB3Adapter
from mc_rl.reinforce import ReinforceAdapter

torch.set_num_threads(1)
world=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
env=CastleEnv(world,job_id='collector-fault');report={}
try:
    env._call('SetConfig',dict(mode='SPRINT'))
    custom=ReinforceAdapter(env);custom.learn(32)
    tags=custom.last_batch_provenance
    assert len(tags)==32 and len({t['request_id'] for t in tags})==32
    assert all(t['world_uuid']==world and t['episode_id'] for t in tags)
    report['custom']=tags
    model=SB3Adapter('DQN',env,learning_starts=8,batch_size=8,buffer_size=128,
        train_freq=1,seed=11,device='cpu')
    model.learn(16);buffer=model.model.replay_buffer
    before=buffer.size();tick=env.world['tick']
    changed=env._call('TransferActor',dict(env.leases[0],next_controller_id='external-takeover'))
    try:
        model.model.learn(1,reset_num_timesteps=False)
    except RuntimeError as error:
        assert 'CONTROL_CONFLICT' in str(error)
        report['rejection']=str(error)
    else:raise AssertionError('Old actor session accepted')
    assert buffer.size()==before==16 and env.last_transition is None
    try:env.transition_metadata()
    except RuntimeError:report['stale_metadata']='REJECTED'
    else:raise AssertionError('Previous transition reused after a failed step')
    env.actor_session=changed['actor_session_id'];env.leases[0]['actor_session_id']=env.actor_session
    env._call('Observe');assert env.world['tick']==tick
    env.reset(seed=11);model.learn(16)
    assert buffer.size()==32 and buffer.provenance[31,0]['episode_id']==env.world['episode_id']
    report.update(status='PASS',before=before,failed_added=0,after_recovery=buffer.size())
    print('NATIVE_CUSTOM_PROVENANCE_CONFLICT_DISCARD_RECOVERY_PASS',before,buffer.size())
finally:
    env.close();Path('fan-out/collector-fault.json').write_text(json.dumps(report,indent=2))
