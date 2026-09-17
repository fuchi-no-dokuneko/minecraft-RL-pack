# Hunger reference / 飢餓對照 / 饥饿对照

EN: `HungerProbe` compares Human R/S with an ordinary `ServerPlayerEntity`
in the same native JVM, survival mode and hard difficulty. Both use original
food handling. Every completed tick records food, saturation, exhaustion,
health, food timer, held count and item-use state. No food simulation is mocked.

繁體：探針在同一原生JVM、生存模式及困難難度，將人類R／S與普通
`ServerPlayerEntity`比較。兩者沿用原版食物處理，每tick記錄食物、飽食度、
疲勞、生命、食物計時、手持數量及使用狀態；未模擬食物系統。

简体：探针在同一原生JVM、生存模式及困难难度，将人类R／S与普通
`ServerPlayerEntity`比较。两者沿用原版食物处理，每tick记录食物、饱食度、
疲劳、生命、食物计时、手持数量及使用状态；未模拟食物系统。

| Case / 案例 | Ticks | Actual / 實際 / 实际 |
|---|---:|---|
| Saturated healing / 飽食恢復 / 饱食恢复 | 120 | HP 10 → 13.500001 |
| Slow healing / 慢速恢復 / 慢速恢复 | 240 | HP 10 → 11; food 18 → 17 |
| Starvation / 飢餓 / 饥饿 | 240 | HP 20 → 17 |
| Apple / 蘋果 / 苹果 | 80 | food 10 → 14; count 1 → 0 |
| Sprint expenditure / 衝刺消耗 / 冲刺消耗 | 400 | saturation 5 → 3 |

EN: Five traces match: 1,085 rows per player, including initial states.
Sprint expenditure feeds the native travel-stat method 0.28 blocks/tick;
it compares food accounting, not client movement packets. Live Actor sprinting
and Human S patrol are checked separately by `live_hunger_toggle.py`.
This does not qualify the complete player ability or networking matrix.

繁體：五組軌跡連初始狀態共每角色1085列相等。衝刺案例向原版移動統計方法
提供每tick0.28格，對照食物結算，未驗證客戶端移動封包。實際角色衝刺及S巡邏
由另一接口測試覆蓋；此結果不代表完整玩家能力或網絡矩陣。

简体：五组轨迹连初始状态共每角色1085行相等。冲刺案例向原版移动统计方法
提供每tick0.28格，对照食物结算，未验证客户端移动封包。实际角色冲刺及S巡逻
由另一接口测试覆盖；此结果不代表完整玩家能力或网络矩阵。

```bash
02-minecraft-runtime/build.sh build remapProbeJar
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_hunger_reference.py
```

EN: Stop any observer of B first. The runner stops B, uses port 25566 for the
probe, then restores B. A stays online. Evidence: `fan-out/hunger-reference/`
contains launch, console, result and per-tick JSONL.

繁體：先停止B觀察端。程式暫停B，於25566執行探針後恢復B；A維持運行。
證據目錄包含啟動、日誌、結果及逐tick資料。

简体：先停止B观察端。程序暂停B，于25566执行探针后恢复B；A维持运行。
证据目录包含启动、日志、结果及逐tick数据。
