# Step input boundary / 步進輸入邊界 / 步进输入边界

EN: Step start and completion clear external action input. Built-in AI retains its native movement state between quotas; freezing stops simulation updates. Explicit control handoff still clears that actor's old input.

繁體：Step開始及完成清除外部動作輸入。內建AI在配額之間保留原生移動狀態，凍結停止模擬更新；控制交接仍清除該角色舊輸入。

简体：Step开始与完成清除外部动作输入。内建AI在配额之间保留原生移动状态，冻结停止模拟更新；控制交接仍清除该角色旧输入。

EN: Previously all actors were cleared. After1000 matching simulation ticks, two zombies had forward input0.22540002 and0.33810002 in PLAY, but zero after SPRINT completion. The failure and full traces remain in fan-out/system-replay-step-input-clearing; state-diagnosis.json identifies the two fields. Clearing only EXTERNAL actors removes this difference while retaining AI fields in comparison.

繁體：原本清除所有角色；1000個模擬tick相等後，PLAY兩隻殭屍前進輸入為0.22540002及0.33810002，SPRINT完成卻歸零。上述目錄保留失敗及完整軌跡；僅清除EXTERNAL角色後差異消失，比較仍含AI欄位。

简体：原先清除所有角色；1000个模拟tick相等后，PLAY两只僵尸前进输入为0.22540002及0.33810002，SPRINT完成却归零。该目录保留失败与完整轨迹；仅清除EXTERNAL角色后差异消失，比较仍含AI字段。

EN: MC064 compares one1000-tick SPRINT quota and four250-tick quotas against PLAY with identical scheduled actions. Split boundaries follow scripted neutral input, preserving equal external-action duration. See [results](system-results.md).

繁體：MC064以相同動作比較單段1000tick、四段250tick及PLAY；分段位於腳本neutral之後，外部動作期限一致，結果見連結。

简体：MC064以相同动作比较单段1000tick、四段250tick与PLAY；分段位于脚本neutral之后，外部动作期限一致，结果见链接。
