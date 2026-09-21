import json,sys
from pathlib import Path
import numpy as np
import torch
from mc_rl.rgb_env import RgbEnv

torch.set_num_threads(2)
torch.manual_seed(11)
name=sys.argv[1] if len(sys.argv)>1 else 'a'
wid=json.loads(Path(f"02-minecraft-runtime/data/{name}/instance.json").read_text())["world_uuid"]
camera=sys.argv[2] if len(sys.argv)>2 else 'train'
env=RgbEnv(wid,camera_id=camera)
model=torch.nn.Sequential(torch.nn.Conv2d(3,8,5,stride=4),torch.nn.ReLU(),
    torch.nn.Conv2d(8,16,3,stride=4),torch.nn.ReLU(),torch.nn.AdaptiveAvgPool2d(4),
    torch.nn.Flatten(),torch.nn.Linear(256,5))
optimizer=torch.optim.Adam(model.parameters(),lr=.0003)
trace=[]
try:
    env._call("SetConfig",{"mode":"SPRINT"})
    observation,_=env.reset(seed=11)
    assert env.observation_space.contains(observation)
    before=torch.cat([p.detach().flatten().clone() for p in model.parameters()])
    for action in [2,2,0,3]:
        tensor=torch.from_numpy(observation.copy()).permute(2,0,1).unsqueeze(0).float()/255
        q=model(tensor)[0,action]
        following,reward,terminated,truncated,info=env.step(action)
        assert env.observation_space.contains(following)
        with torch.no_grad():
            next_tensor=torch.from_numpy(following.copy()).permute(2,0,1).unsqueeze(0).float()/255
            target=torch.tensor(reward)+(.99*model(next_tensor).max() if not terminated else 0)
        loss=(q-target).square()
        optimizer.zero_grad();loss.backward()
        assert torch.isfinite(loss) and all(torch.isfinite(p.grad).all() for p in model.parameters())
        optimizer.step()
        trace.append(dict(world_uuid=wid,episode_id=env.world["episode_id"],frame=env.frame_info,
                          reward=reward,loss=float(loss.detach())))
        observation=following
        if terminated or truncated:observation,_=env.reset(seed=11)
    after=torch.cat([p.detach().flatten() for p in model.parameters()])
    delta=float((after-before).abs().sum())
    assert delta>0
    torch.save(model.state_dict(),"fan-out/rgb-model.pt")
    model.load_state_dict(torch.load("fan-out/rgb-model.pt",weights_only=True))
    print("REAL_RGB_MODEL_UPDATE_PASS",delta)
    Path("fan-out/rgb-model.json").write_text(json.dumps(dict(parameter_delta=delta,device="cpu",transitions=trace),indent=2))
finally:env.close()
