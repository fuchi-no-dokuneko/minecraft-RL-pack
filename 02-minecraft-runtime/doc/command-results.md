# Command results / 指揮結果 / 指挥结果

EN: Requirement22.1–22.3 passes native four-species selection, creeper arrival
explosion, last-hit precedence, external-movement override, expiry and a
blocked-path case. Targets retain impact positions and source events.

繁體：第22.1–22.3項通過原生四物種選取、苦力怕抵達爆炸、後命中優先、
覆蓋外部移動、到期及受阻尋路案例。目標保存命中位置與來源事件。

简体：第22.1–22.3项通过原生四物种选取、苦力怕抵达爆炸、后命中优先、
覆盖外部移动、到期及受阻寻路案例。目标保存命中位置与来源事件。

EN: The group case selects four R monsters within radius4 and leaves an
outside witch unchanged. The creeper reaches tolerance1, explodes once, dies,
and creates attributed damage and a soul-drop decision. The override case
throws two potions, checks event order, rejects competing external movement
as the effective movement source, and resumes that source after expiry.

繁體：群組案例選中半徑4內四種R怪物，範圍外女巫維持原目標；苦力怕
抵達容差1後只爆炸一次，死亡、傷害與靈魂石判定可追溯。覆蓋案例投兩瓶
藥水並核對事件順序；外部移動不能取代有效指揮目標，到期後恢復。

简体：群组案例选中半径4内四种R怪物，范围外女巫保持原目标；苦力怕
抵达容差1后只爆炸一次，死亡、伤害与灵魂石判定可追溯。覆盖案例投两瓶
药水并核对事件顺序；外部移动不能替代有效指挥目标，到期后恢复。

EN: A zombie at (2.5,64,-11.5) is enclosed by real glass blocks. A command
hits outside at tick4. Native navigation reports PATH_BLOCKED at tick6;
the zombie stays inside its cell. The effect remains until tick83 and
expires once at tick84, 

繁體：殭屍位於(2.5,64,-11.5)，由真實玻璃方塊圍住；指揮在tick4命中
圍欄外，原生尋路於tick6回報PATH_BLOCKED。殭屍留在格內，效果保持至
tick83，tick84只到期一次，維持原定期限。

简体：僵尸位于(2.5,64,-11.5)，由真实玻璃方块围住；指挥在tick4命中
围栏外，原生寻路于tick6报告PATH_BLOCKED。僵尸留在格内，效果保持至
tick83，tick84只到期一次，维持原定期限。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_command_group.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_command_override.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_command_blocked.py
```

EN: Evidence: `fan-out/command-group-native.json`, `command-override-native.json`,
`command-blocked-result.json` and `command-blocked-trace.json`. No GUI claim.
繁體：上述原生請求與結果保存證據；本次沒有GUI驗收宣稱。
简体：上述原生请求与结果保存证据；本次没有GUI验收宣称。
