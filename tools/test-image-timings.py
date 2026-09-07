"""Measure native capture, real frame transfer and policy inference separately."""
import gzip,json,time,hashlib
from pathlib import Path
import torch
from lab.rpc import Client
from capture_timing import timed_capture

out=Path('evidence/training/image-timing');out.mkdir(parents=True,exist_ok=True)
torch.manual_seed(712367);c=Client();captures=[];samples=[]
assert c.call('InitScenario',data={'seed':712367})['ok']
model=torch.nn.Sequential(torch.nn.Conv2d(3,4,5,stride=4),torch.nn.ReLU(),
 torch.nn.AdaptiveAvgPool2d(1),torch.nn.Flatten(),torch.nn.Linear(4,8))
optimizer=torch.optim.Adam(model.parameters(),lr=.001)
before=[p.detach().clone() for p in model.parameters()]
for actor in ['human','advanced']:
    for _ in range(2):
        tick=c.call('Observe')['tick'];assert c.call('Step',expected_tick=tick,ticks=1)['ok']
        rgb,meta=timed_capture(c,actor=actor,camera='follow',output=out/actor)
        assert meta['ready'] and meta['server_tick']==meta['tick_after_capture']==tick+1
        assert rgb.shape==(128,128,3);captures.append(meta)
        samples.append(torch.from_numpy(rgb.copy()).permute(2,0,1).float()/255.)
batch=torch.stack(samples);labels=torch.tensor([0,1,2,3]);tick=c.call('Observe')['tick']
start=time.perf_counter();logits=model(batch);inference=time.perf_counter()-start
start=time.perf_counter();loss=torch.nn.functional.cross_entropy(logits,labels)
optimizer.zero_grad();loss.backward();gradient=sum(p.grad.norm().item() for p in model.parameters())
optimizer.step();update=time.perf_counter()-start
delta=sum((p-q).abs().sum().item() for p,q in zip(model.parameters(),before))
torch.save(model.state_dict(),out/'policy.pt');model.load_state_dict(torch.load(out/'policy.pt',weights_only=True))
tick_delta=c.call('Observe')['tick']-tick;c.close()
assert torch.isfinite(loss) and gradient>0 and delta>0 and tick_delta==0
result={'pass':True,'captures':captures,'inference_seconds':inference,'loss_backward_update_seconds':update,
 'loss':loss.item(),'gradient_norm':gradient,'parameter_delta':delta,'model_wait_tick_delta':tick_delta,
 'policy_gpu_bytes':0,'device':'cpu','model_loaded':True,
 'transfer_scope':'Actual first NumPy memmap creation and copy within the live observer; no substituted data',
 'native_capture_scope':'Existing native framebuffer capture, resize and mapped-file write counter',
 'harness_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
 for p in [Path(__file__),Path(__file__).with_name('capture_timing.py')]}}
with gzip.open(out/'result.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({k:v for k,v in result.items() if k!='captures'}))
