import argparse,json
from pathlib import Path
import torch
from stable_baselines3 import DQN
from mc_rl.env import CastleEnv
from mc_rl.evaluate import evaluate

torch.set_num_threads(1)
parser=argparse.ArgumentParser();parser.add_argument('--instance',choices=('a','b'),default='b')
parser.add_argument('--model',default='fan-out/castle-learning/model.zip')
parser.add_argument('--output',default='fan-out/loaded-policy-current.json')
args=parser.parse_args()
instance=json.loads(Path(f"02-minecraft-runtime/data/{args.instance}/instance.json").read_text())
env=CastleEnv(instance["world_uuid"],job_id="loaded-policy-current-runtime")
try:
    env._call("SetConfig",{"mode":"SPRINT"})
    model=DQN.load(args.model,env=env)
    success=evaluate(env,lambda obs:model.predict(obs,deterministic=True)[0],args.output)
    assert success>=16,success
    print("LOADED_POLICY_CURRENT_RUNTIME_PASS",success,"/20",instance)
finally:env.close()
