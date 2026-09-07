"""A measured CPU policy update from native CraftGround RGB observations."""
import gzip,json,time
from pathlib import Path
import torch
from .rpc import Client
from .observer import capture

def train(output):
    root=Path(output);root.mkdir(parents=True,exist_ok=True)
    torch.manual_seed(712367);c=Client();records=[];samples=[]
    model=torch.nn.Sequential(torch.nn.Conv2d(3,4,5,stride=4),torch.nn.ReLU(),
      torch.nn.AdaptiveAvgPool2d(1),torch.nn.Flatten(),torch.nn.Linear(4,8))
    optimizer=torch.optim.Adam(model.parameters(),lr=.001)
    before=[p.detach().clone() for p in model.parameters()]
    for actor in ['human','advanced']:
        for _ in range(2):
            state=c.call('Observe');assert c.call('Step',expected_tick=state['tick'],ticks=1)['ok']
            rgb,meta=capture(c,actor=actor,camera='follow',output=root/actor)
            assert meta['ready'],meta
            assert meta['server_tick']==meta['tick_after_capture']
            samples.append(torch.tensor(rgb.copy()).permute(2,0,1).float()/255.)
            records.append(meta)
    tick=c.call('Observe')['tick'];start=time.perf_counter()
    logits=model(torch.stack(samples));loss=torch.nn.functional.cross_entropy(logits,torch.tensor([0,1,2,3]))
    optimizer.zero_grad();loss.backward();gradient=sum(p.grad.norm().item() for p in model.parameters())
    optimizer.step();seconds=time.perf_counter()-start
    delta=sum((p-q).abs().sum().item() for p,q in zip(model.parameters(),before))
    torch.save(model.state_dict(),root/'image-policy.pt')
    model.load_state_dict(torch.load(root/'image-policy.pt',weights_only=True))
    result={'loss':loss.item(),'gradient_norm':gradient,'parameter_delta':delta,
      'inference_and_update_seconds':seconds,'model_wait_tick_delta':c.call('Observe')['tick']-tick,
      'device':'cpu','policy_gpu_bytes':0,'loaded':True,'captures':records}
    with gzip.open(root/'image-training.json.gz','wt') as f:json.dump(result,f)
    c.close();print(json.dumps({k:v for k,v in result.items() if k!='captures'}))
    assert torch.isfinite(loss) and delta>0 and gradient>0 and result['model_wait_tick_delta']==0

if __name__=='__main__':
    import sys
    train(sys.argv[1])
