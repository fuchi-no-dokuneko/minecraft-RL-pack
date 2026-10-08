# World reload / 世界重載 / 世界重载

EN / 繁 / 简: [Native AI continuation evidence / 原生AI續跑 / 原生AI续跑](checkpoint-continuation.md).

EN: Normal shutdown flushes the native world and stores gameplay state in `world/data/mc_runtime_state.dat`. A clean reload preserves the episode and tick, restores actor NBT, identities, inventories, skills, patrols, ledgers and gameplay RNG streams, and starts FROZEN with cleared control leases. The process incarnation increases; native numeric entity IDs can change. Reset still restores opening configuration, stock, actors and castle materials.

繁體：正常停止會保存原生世界與玩法紀錄。乾淨重載保留回合及 tick，恢復身份、背包、技能、巡邏、帳本與玩法亂數；控制租約清除，世界保持凍結。程序世代增加，原生數字實體ID可變；Reset 仍回到開局配置、庫存、角色及城堡材料。

简体：正常停止保存原生世界与玩法记录。干净重载保留回合及 tick，恢复身份、背包、技能、巡逻、账本与玩法随机序列；清除控制租约并保持冻结。进程世代增加，原生数字实体ID可变；Reset 仍恢复开局基准。

EN: Loading first consumes the clean marker. An interrupted process uses UNCLEAN_RESET: a new episode at tick 0 from the last durable baseline. Changes to the baseline after that save are not durable. Active Step/Reset prevents a clean checkpoint. This does not restore a training transition or platform task session. Full AI internals, mounts, dimensions and all vanilla transient state remain unqualified; persistence coverage stays PENDING.

繁體：載入先消耗乾淨標記。程序中斷後以最後已保存基準建立新回合、tick0；保存後新增的基準修改不保證保留。進行中的 Step／Reset 不產生乾淨檢查點。訓練轉移與平台任務會話不在恢復範圍；完整AI、騎乘、維度及原版暫態仍待驗證。

简体：加载先消耗干净标记。进程中断后从最后已保存基准建立新回合、tick0；保存后新增的基准修改不保证保留。进行中的 Step／Reset 不产生干净检查点。训练转移与平台任务会话不恢复；完整AI、骑乘、维度及原版暂态仍待验证。

EN / 繁 / 简: Native tests / 原生測試 / 原生测试 use world B and the platform venv:

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_checkpoint.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_checkpoint_crash.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_checkpoint_projectiles.py
```
