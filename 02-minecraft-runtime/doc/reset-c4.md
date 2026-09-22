# C4 Reset / 綜合重設 / 综合重设

EN: MC159 completed 100 runtime resets and one process rebuild. Before each
reset, the live game performs birth, purchase, trade, storage transfer, TNT
death, player respawn, monster revival, patrol, summoning, a spawn effect,
configuration changes and castle material replacement. The complete selected
world snapshot, 197 regional records and individual advancement queries equal
the initial baseline. No game service is mocked.

繁體：MC159已完成100次運行期重設及一次程序重建。每次先在遊戲執行出生、
購買、交易、庫存轉移、TNT死亡、玩家重生、怪物復活、巡邏、召喚、生成效果、
設定變更及城堡材料替換。完整選定世界快照、197筆區域資料及個人成就查詢
與初始基準相等；沒有模擬遊戲服務。

简体：MC159已完成100次运行期重设及一次程序重建。每次先在游戏执行出生、
购买、交易、库存转移、TNT死亡、玩家重生、怪物复活、巡逻、召唤、生成效果、
设置变更及城堡材料替换。完整选定世界快照、197条区域数据及个人成就查询
与初始基准相等；没有模拟游戏服务。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_c4_reset.py \
  --cycles 100 --rebuilds 1 --label mc159-c4
```

EN: Results and raw request/reply traces are local under `fan-out/mc159-c4-*`.
Comparison excludes runtime identity and absolute native time using the shared
baseline normalizer. Separate fixtures cover queued block events, automation,
unloaded chunks, Nether cleanup, checkpoint reload and frame identity.
One rebuild proves this case; the 100-rebuild qualification remains pending.

繁體：結果及原始請求／回覆位於本機`fan-out/mc159-c4-*`。共用基準正規化排除
運行身份及原版絕對時間。排程事件、自動化、卸載區塊、下界清理、存檔重載及
影格身份有獨立案例；一次重建證明本案例，100次重建資格仍待完成。

简体：结果及原始请求／回复位于本机`fan-out/mc159-c4-*`。共用基准正规化排除
运行身份及原版绝对时间。排程事件、自动化、卸载区块、下界清理、存档重载及
影格身份有独立案例；一次重建证明本案例，100次重建资格仍待完成。
