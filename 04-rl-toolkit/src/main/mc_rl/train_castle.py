import argparse
import json
import subprocess
from pathlib import Path
import torch
from stable_baselines3 import DQN
from .env import CastleEnv
from .evaluate import evaluate
from .provenance import TaggedReplayBuffer
from .training_progress import TrainingProgress


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--world", default="b")
    parser.add_argument("--output", required=True)
    parser.add_argument("--job-id")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[4]
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    config = json.loads((root/"04-rl-toolkit/config/content-config/castle-training.json").read_text())
    config["source_commit"] = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    (output/"config.json").write_text(json.dumps(config, indent=2))
    config.pop("source_commit")
    total = config.pop("total_timesteps")
    instance = json.loads((root/f"02-minecraft-runtime/data/{args.world}/instance.json").read_text())
    torch.set_num_threads(1)
    job_id=args.job_id or output.name
    env = CastleEnv(instance["world_uuid"], job_id=job_id)
    try:
        env._call("SetConfig", {"mode":"SPRINT"})
        model = DQN("MlpPolicy", env, replay_buffer_class=TaggedReplayBuffer, **config)
        predict = lambda obs: model.predict(obs, deterministic=True)[0]
        before = evaluate(env, predict, output/"before.json")
        random = evaluate(env, None, output/"random.json")
        initial = torch.cat([p.detach().flatten().clone() for p in model.policy.parameters()])
        progress=TrainingProgress(output,job_id)
        try:model.learn(total,callback=progress)
        except BaseException:
            progress.finish('ABORTED');raise
        delta = float((torch.cat([p.detach().flatten() for p in model.policy.parameters()])-initial).abs().sum())
        loss = float(model.logger.name_to_value["train/loss"])
        assert delta>0 and torch.isfinite(torch.tensor([delta,loss])).all()
        assert all(torch.isfinite(p.grad).all() for p in model.policy.parameters() if p.grad is not None)
        model.save(output/"model")
        (output/"model.adapter.json").write_text(json.dumps(dict(algorithm="DQN")))
        loaded = DQN.load(output/"model", env=env)
        success = evaluate(env, lambda obs: loaded.predict(obs, deterministic=True)[0], output/"loaded.json")
        result = dict(before=before, random=random, loaded=success, parameter_delta=delta, loss=loss,
                      transitions=model.num_timesteps, policy_pass=success>=16 and success>max(before,random))
        (output/"result.json").write_text(json.dumps(result, indent=2))
        print(result, flush=True)
    except BaseException:
        from .training_failure import record
        record(env,output);raise
    finally:
        env.close()


if __name__ == "__main__":
    main()
