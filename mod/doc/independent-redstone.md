Independent reference / 獨立對照 / 独立对照

`mod/run-gametest.sh` starts the same Minecraft version with Hub and its
TickController disabled. Seven GameTests include survival, five circuits and a 49-frame
reference recorded at normal world tick boundaries.
`./run-python tools/test-reference-redstone.py` compares three PLAY and three
SPRINT runs against that reference.

GameTest 對照停用 Hub 與 TickController，保留原版世界推進。
五組電路採集 49 幀，再與 PLAY／SPRINT 各三次重放比較。
GameTest 对照停用 Hub 与 TickController，保留原版世界推进。
五组电路采集 49 帧，再与 PLAY／SPRINT 各三次重放比较。

All six comparisons passed: block states, received power, scheduled tick
times, priorities and regional update ordering matched. Global sequence
numbers include unrelated updates outside the region; comparison replaces
them with their sorted ranks while preserving raw values in evidence.
Lighting, biome and surface height are outside this circuit comparison.

六次比較皆通過。全域更新序號包含區外事件，因此比較區內相對次序；
原始數字完整保存。光照、生態域及表面高度不屬本電路比較。
六次比较均通过。全局更新序号包含区外事件，因此比较区内相对次序；
原始数字完整保存。光照、生态域及表面高度不属本电路比较。

Evidence / 證據 / 证据:
`evidence/gametest/reference.json.gz`, `evidence/gametest/report.xml`,
`evidence/commands/1788810875413107727-matching-reference-pending-queue.json`.
Earlier unnormalized failures remain under `evidence/trajectories/independent-*`.

Reference reset clears pending updates before circuit construction.
對照重設在建立電路前清理待執行更新。
对照重置在建立电路前清理待执行更新。
