from collections import Counter
import json
from pathlib import Path
import torch


def parameters(model):
    return torch.cat([p.detach().flatten().clone() for p in model.policy.parameters()])


def trained(model,before,worlds,job_id):
    buffer=model.replay_buffer
    rows=buffer.provenance[:buffer.size()].flatten().tolist()
    assert rows and all(v['job_id']==job_id and v['episode_id'] for v in rows)
    counts=Counter(v['world_uuid'] for v in rows)
    assert set(counts)==set(worlds),counts
    delta=float((parameters(model)-before).abs().sum())
    loss=float(model.logger.name_to_value['train/loss'])
    gradients=[p.grad for p in model.policy.parameters() if p.grad is not None]
    assert delta>0 and torch.isfinite(torch.tensor([loss,delta])).all() and gradients
    assert all(torch.isfinite(g).all() for g in gradients)
    return dict(job_id=job_id,transitions=model.num_timesteps,world_counts=dict(counts),
                episodes=len({(v['world_uuid'],v['episode_id']) for v in rows}),
                parameter_delta=delta,loss=loss,policy_threshold='NOT_TESTED')


def loaded_actions(model,loaded,env,count,path):
    observation=env.reset();rows=[]
    for _ in range(count):
        action=model.predict(observation,deterministic=True)[0]
        assert (action==loaded.predict(observation,deterministic=True)[0]).all()
        observation,_,_,infos=env.step(action)
        for info in infos:
            assert info['provenance']['episode_id']==info['episode_id']
            rows.append(info['provenance'])
    Path(path).write_text(json.dumps(rows,indent=2))
    return len(rows)
