# Castle gate / 城堡終點 / 城堡终点

EN: The success gate now requires a living, enabled R monster inside the
half-open target box: x,z=[0,1), y=[64,66). Initial terminal layouts return
SCENE_START_TERMINAL before Reset changes the episode or Actors. Dead
controlled witches also fail this preflight. Humans and upper X/Z boundary
positions remain valid starts without monster success.

繁體：成功判定要求存活且啟用的R怪物位於半開目標盒：x,z=[0,1)、y=[64,66)。
開局已終止的配置在改變回合或角色之前回傳SCENE_START_TERMINAL；受控女巫
開局死亡亦拒絕。人類及位於XZ最大邊界的角色可正常開局，不會判為怪物成功。

简体：成功判定要求存活且启用的R怪物位于半开目标盒：x,z=[0,1)、y=[64,66)。
开局已终止的配置在改变回合或角色之前返回SCENE_START_TERMINAL；受控女巫
开局死亡亦拒绝。人类及位于XZ最大边界的角色可正常开局，不会判为怪物成功。

EN: A native lever and piston push each of the four monster species into the
target. Enabled cases finish at tick2 with success reward20; retries return
the same result and later steps return EPISODE_FINISHED. After disabling each
species, the same push advances all ten ticks with no success reward. Five
terminal starts are rejected without mutation; three valid starts remain live.

繁體：原生拉桿與活塞將四種怪物各推入目標；啟用時均於tick2結束並給二十分，
重送回傳原結果，後續步進回傳EPISODE_FINISHED。停用各物種後同樣操作完成
十tick且成功分為零。五個終止開局拒絕且狀態不變，三個合法開局保持進行中。

简体：原生拉杆与活塞将四种怪物各推入目标；启用时均于tick2结束并给二十分，
重发返回原结果，后续步进返回EPISODE_FINISHED。停用各物种后同样操作完成
十tick且成功分为零。五个终止开局拒绝且状态不变，三个合法开局保持进行中。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_castle_goal.py
```

EN: `fan-out/castle-goal-result.json` and trace contain sixteen cases. The
prior disabled-species false success and accepted terminal start are retained
in `castle-goal-before/`. Learning evidence is documented in the RL module.

繁體：上述結果及軌跡包含十六案例；修正前停用物種誤判成功及接受終止開局
保存於castle-goal-before；學習證據另見RL模組。

简体：上述结果及轨迹包含十六案例；修正前停用物种误判成功及接受终止开局
保存于castle-goal-before；学习证据另见RL模块。
