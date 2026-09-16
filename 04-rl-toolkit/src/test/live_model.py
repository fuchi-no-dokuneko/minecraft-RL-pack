import json
from pathlib import Path
import torch
from stable_baselines3.common.env_checker import check_env
from mc_rl.env import CastleEnv
from mc_rl.models import SB3Adapter

world = json.loads(Path("02-minecraft-runtime/data/a/instance.json").read_text())["world_uuid"]
env = CastleEnv(world)
try:
    env._call("SetConfig", {"mode": "SPRINT"})
    check_env(env)
    adapter = SB3Adapter("DQN", env, learning_starts=8, batch_size=8,
        buffer_size=128, train_freq=4, gradient_steps=1, seed=11, device="cpu")
    before = torch.cat([p.detach().flatten().clone() for p in adapter.model.policy.parameters()])
    adapter.learn(64)
    after = torch.cat([p.detach().flatten() for p in adapter.model.policy.parameters()])
    delta = float((after-before).abs().sum())
    loss = float(adapter.model.logger.name_to_value["train/loss"])
    gradients = [p.grad for p in adapter.model.policy.parameters() if p.grad is not None]
    assert delta > 0 and torch.isfinite(after).all()
    assert gradients and all(torch.isfinite(g).all() for g in gradients)
    assert torch.isfinite(torch.tensor(loss))
    tags = adapter.model.replay_buffer.provenance[:adapter.model.replay_buffer.size()].tolist()
    assert all(t[0]["world_uuid"] == world and t[0]["episode_id"] for t in tags)
    adapter.save("fan-out/dqn-smoke")
    loaded = SB3Adapter.load("DQN", "fan-out/dqn-smoke", env)
    observation, _ = env.reset(seed=11)
    for _ in range(100):
        observation, _, terminated, truncated, _ = env.step(loaded.predict(observation))
        if terminated or truncated:
            observation, _ = env.reset(seed=11)
    result = dict(parameter_delta=delta, loss=loss, finite_gradients=True,
                  replay_entries=len(tags), loaded_actions=100, policy_threshold="NOT_TESTED")
    Path("fan-out/dqn-smoke.json").write_text(json.dumps(result, indent=2))
    print("DQN_UPDATE_AND_LOAD_PASS", result)
finally:
    env.close()
