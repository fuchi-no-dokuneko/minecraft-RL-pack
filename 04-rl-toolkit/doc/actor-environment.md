# Actor environments / 角色環境 / 角色环境

EN: `mc_rl.actor_env.ActorEnv` uses the same sessions, Step, reward evaluator,
termination and handoff as CastleEnv. TaskDefinition.environment declares one
controlled species, scene, tick quota, ordered float32 observation fields and
a Discrete action mapping of shared ActionFrame templates. Runtime actor and
session IDs are attached when submitting; they are absent from templates.

繁體：ActorEnv共用城堡環境的會話、步進、獎勵、終止及交接。任務宣告
受控物種、場景、tick配額、float32觀測欄位及離散動作映射；角色與會話
身份在送出時填入，不寫進動作模板。

简体：ActorEnv共用城堡环境的会话、步进、奖励、终止及交接。任务声明
受控物种、场景、tick配额、float32观测字段及离散动作映射；角色与会话
身份在发送时填入，不写进动作模板。

```python
from mc_rl.actor_env import ActorEnv
task = {"environment": {
    "actor_kind": "witch_r", "step_ticks": 20,
    "observation_fields": ["x", "z", "health", "revive"],
    "actions": [{}, {"operation": {"action_type": "cast_potion",
        "args": {"potion_kind": "REVIVE",
                 "launch_direction": {"x": 0, "y": -1, "z": 0}}}}]}}
env = ActorEnv(world_uuid, task)
try:
    observation, info = env.reset(seed=11)
    observation, reward, terminated, truncated, info = env.step(1)
finally:
    env.close()
```

EN: Box shape equals the field count; coordinates and velocities use native
units. Both witch_r and human_r are supported. The first matching baseline
actor is controlled. Resource/capability rejections raise an environment error,
clear last_transition and do not enter the replay buffer. Existing castle/RGB
adapters retain their five-action mapping. Generic RGB and multi-actor task
adapters remain outside this implementation.

繁體：Box形狀取欄位數，座標速度使用原生單位；控制首個符合物種的角色。
資源或能力拒絕會清除轉移並回報錯誤。通用圖片及多角色適配仍待完成。

简体：Box形状取字段数，坐标速度使用原生单位；控制首个符合物种的角色。
资源或能力拒绝会清除转移并报告错误。通用图片及多角色适配仍待完成。

Evidence / 證據 / 证据 in `fan-out/`: `actor-env-result.json` (Gym/SB3),
`actor-abilities-result.json` (three potions and empty-stock rejection),
`actor-human-result.json` (storage/TNT/souls/handoff),
`mcp-actor-task-result.json` (shared MCP schema and native summon),
`actor-task-reload-result.json` (native task checkpoint restoration).
Reproduce using corresponding `src/test/live_actor*.py` with module venvs.
