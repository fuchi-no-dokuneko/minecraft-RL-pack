"""One measured PyTorch update from real Fabric observations."""
import json
from pathlib import Path
import time
import numpy as np
from .gym_env import SingleActorEnv

def train(output):
    import torch
    torch.manual_seed(712367)
    env=SingleActorEnv();obs,_=env.reset(seed=712367)
    model=torch.nn.Sequential(torch.nn.Linear(8,32),torch.nn.Tanh(),torch.nn.Linear(32,8))
    opt=torch.optim.Adam(model.parameters(),lr=.001)
    before=[p.detach().clone() for p in model.parameters()]
    rewards=[];log_probs=[];start=time.perf_counter()
    for _ in range(16):
        values=torch.tensor(obs['observation']/100.)
        logits=model(values);mask=torch.tensor(obs['action_mask'],dtype=torch.bool)
        distribution=torch.distributions.Categorical(logits=logits.masked_fill(~mask,-1e9))
        action=distribution.sample();log_probs.append(distribution.log_prob(action))
        obs,reward,terminated,truncated,_=env.step(action.item());rewards.append(reward)
        if terminated or truncated:break
    loss=-(torch.stack(log_probs)*torch.tensor(rewards)).mean()
    opt.zero_grad();loss.backward()
    grad=float(sum(p.grad.norm().item() for p in model.parameters()));opt.step()
    change=float(sum((a-b).abs().sum().item() for a,b in zip(model.parameters(),before)))
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    torch.save(model.state_dict(),output/'policy.pt')
    model.load_state_dict(torch.load(output/'policy.pt',weights_only=True))
    result={'loss':loss.item(),'finite':bool(torch.isfinite(loss)),
      'gradient_norm':grad,'parameter_delta':change,'steps':len(rewards),
      'seconds':time.perf_counter()-start,'device':'cpu','loaded':True}
    (output/'training.json').write_text(json.dumps(result,indent=2));env.close()
    print(json.dumps(result))
    assert result['finite'] and grad>0 and change>0 and result['loaded'],result

if __name__=='__main__':
    import sys
    train(sys.argv[1])
