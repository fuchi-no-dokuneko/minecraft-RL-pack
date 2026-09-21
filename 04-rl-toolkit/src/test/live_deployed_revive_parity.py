import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('03-control-platform/src/test').resolve()))
from revive_parity_case import options,summarize,native_template
from actor_env_probe import Probe,task
from mc_rl.models import SB3Adapter


out=dict(cases=[],scope='Constant-action exported policy validates deployment routing, not learned skill');env=None
try:
    for blocked in (True,False):
        env=Probe(task('witch_r',[{},native_template()],21),'deployed-revive-parity-'+str(blocked),'b')
        obs,_=env.reset(seed=11,options=options(blocked));before=env.world.copy()
        if blocked:
            actor=env.world['actors'][2]['actor_uuid']
            lease=env._call('AcquireActor',dict(actor_uuid=actor,controller_id='fixture'))
            env.leases.append(dict(actor_uuid=actor,actor_session_id=lease['actor_session_id']))
        model=SB3Adapter('DQN',env,seed=11,buffer_size=2,device='cpu')
        import torch
        with torch.no_grad():
            for parameter in model.model.q_net.parameters():parameter.zero_()
            model.model.q_net.q_net[-1].bias[1]=1
            model.model.q_net_target.load_state_dict(model.model.q_net.state_dict())
        path=Path('04-rl-toolkit/data/deployed-revive-fixture');model.save(path)
        loaded=SB3Adapter.load(path,env);action=int(loaded.predict(obs));assert action==1
        env.step(action);events=env._call('GetEvents')['events']
        out['cases'].append(dict(summary=summarize(before,env.world,events,blocked),
            before=before,after=env.world.copy(),events=events,model_action=action,model_path=str(path)))
        env.close();env=None
    out['status']='PASS';print('DEPLOYED_POLICY_REVIVE_BLOCKED_AND_CLEAR_PARITY_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if env:env.close()
    Path('fan-out/deployment-revive-parity-result.json').write_text(json.dumps(out,indent=2))
