import json
from pathlib import Path
import torch
from mc_rl.env import CastleEnv
from mc_rl.models import SB3Adapter
from mc_rl.reinforce import ReinforceAdapter

torch.set_num_threads(1)
wid=json.loads(Path("02-minecraft-runtime/data/b/instance.json").read_text())["world_uuid"]
env=CastleEnv(wid,job_id="adapter-proof")
results=[]
try:
    env._call("SetConfig",{"mode":"SPRINT"})
    for name in ("PPO","custom_reinforce"):
        adapter=SB3Adapter("PPO",env,n_steps=64,batch_size=32,n_epochs=2,seed=11,device="cpu") if name=="PPO" else ReinforceAdapter(env)
        network=adapter.model.policy if name=="PPO" else adapter.network
        before=torch.cat([p.detach().flatten().clone() for p in network.parameters()])
        adapter.learn(128)
        after=torch.cat([p.detach().flatten() for p in network.parameters()])
        delta=float((after-before).abs().sum())
        gradients=[p.grad for p in network.parameters() if p.grad is not None]
        assert delta>0 and torch.isfinite(after).all() and gradients
        assert all(torch.isfinite(g).all() for g in gradients)
        path=f"fan-out/{name}-adapter"
        adapter.save(path)
        loaded=type(adapter).load(path,env)
        observation,_=env.reset(seed=101)
        for _ in range(100):
            assert int(adapter.predict(observation))==int(loaded.predict(observation))
            observation,_,terminated,truncated,_=env.step(loaded.predict(observation))
            if terminated or truncated:observation,_=env.reset()
        loaded.learn(32)
        tags=loaded.model.rollout_buffer.provenance.flatten() if name=='PPO' else loaded.last_batch_provenance
        assert len(tags)>0 and all(t['world_uuid']==wid and t['episode_id'] for t in tags)
        results.append(dict(adapter=name,parameter_delta=delta,training_transitions=128,
                            loaded_actions=100,loaded_training_tags=len(tags),finite_gradients=True,policy_threshold="NOT_TESTED"))
    Path("fan-out/model-adapters-collector.json").write_text(json.dumps(results,indent=2))
    print("PPO_CUSTOM_ADAPTERS_PASS",results)
finally:env.close()
