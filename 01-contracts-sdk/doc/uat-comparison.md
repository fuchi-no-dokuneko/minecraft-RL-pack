# UAT comparison / UAT對照 / UAT对照

EN: The archived UAT contains completed native-login and keyboard evidence. A read-only comparison now matches that recorded baseline with executed numbered-module results: startup, movement, aiming, jump, attack, weapon use, ability use and control release. All seven shared input categories passed. Current evidence also includes a five-second frozen interval and six native camera modes.

繁體：唯讀舊UAT含已完成的原生登入及鍵鼠證據。本次將該歷史基準與新模組實測對照：啟動、移動、瞄準、跳躍、攻擊、武器、技能及釋放控制；七類共用輸入均通過。新證據另含五秒凍結及六種原生鏡頭。

简体：只读旧UAT含已完成的原生登录及键鼠证据。本次将该历史基准与新模块实测对照：启动、移动、瞄准、跳跃、攻击、武器、技能及释放控制；七类共用输入均通过。新证据另含五秒冻结及六种原生镜头。

```bash
python3 03-control-platform/src/test/compare_uat_baseline.py
```

EN: Evidence: `fan-out/uat-continuity-result.json` names every source. Archived execution is historical; the archived launcher was not rerun or edited. New native requests, states and events remain separate. Comparison concerns shared basic functionality, not numerical identity between different Actor designs or compatibility with old command paths. Full vanilla-player parity remains requirement27.

繁體：結果列出全部來源；舊執行屬歷史證據，未重跑或修改舊啟動器。新原生請求、狀態及事件分開保留。對照範圍為共用基本功能，不要求不同Actor設計的數值相等或舊命令路徑相容；完整原版玩家對照仍屬需求27。

简体：结果列出全部来源；旧执行属于历史证据，未重跑或修改旧启动器。新原生请求、状态及事件分开保留。对照范围为共有基本功能，不要求不同Actor设计的数值相等或旧命令路径兼容；完整原版玩家对照仍属需求27。
