# C4 Reset / 綜合重設 / 综合重设

EN: MC165 completed 100 runtime resets and 100 process rebuilds. Before each
reset, the live game performs birth, purchase, trade, storage transfer, TNT
death, player respawn, monster revival, patrol, summoning, a spawn effect,
configuration changes and castle material replacement. The complete selected
world snapshot, 80 regional records and individual advancement queries equal
the initial baseline. No game service is mocked.

繁體：MC165已完成100次運行期重設及100次程序重建。每次先在遊戲執行出生、
購買、交易、庫存轉移、TNT死亡、玩家重生、怪物復活、巡邏、召喚、生成效果、
設定變更及城堡材料替換。完整選定世界快照、80筆區域資料及個人成就查詢
與初始基準相等；沒有模擬遊戲服務。

简体：MC165已完成100次运行期重设及100次程序重建。每次先在游戏执行出生、
购买、交易、库存转移、TNT死亡、玩家重生、怪物复活、巡逻、召唤、生成效果、
设置变更及城堡材料替换。完整选定世界快照、80条区域数据及个人成就查询
与初始基准相等；没有模拟游戏服务。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_c4_reset.py \
  --cycles 100 --rebuilds 100 --label mc165-c4-final
```

EN: Results and raw request/reply traces are local under `fan-out/mc165-c4-final*`.
Comparison excludes runtime identity and absolute native time using the shared
baseline normalizer. Separate fixtures cover queued block events, automation,
unloaded chunks, Nether cleanup, checkpoint reload and frame identity.
Both Reset modes passed 100 cycles; see [coverage matrix](reset-c4-matrix.md).

繁體：結果及原始請求／回覆位於本機`fan-out/mc165-c4-final*`。共用基準正規化排除
運行身份及原版絕對時間。排程事件、自動化、卸載區塊、下界清理、存檔重載及
影格身份有獨立案例；兩種Reset均通過100次；涵蓋範圍見reset-c4-matrix.md。

简体：结果及原始请求／回复位于本机`fan-out/mc165-c4-final*`。共用基准正规化排除
运行身份及原版绝对时间。排程事件、自动化、卸载区块、下界清理、存档重载及
影格身份有独立案例；两种Reset均通过100次；覆盖范围见reset-c4-matrix.md。
