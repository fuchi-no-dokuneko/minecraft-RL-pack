# Extended motion / 擴充移動 / 扩展移动

EN: MC162 passes 12 native pairs: diagonal movement, backward sprint input,
swimming, diving, elytra gliding and shield sprint input for Human R/S.
Each pair runs 35 ticks against an actual ClientPlayerEntity. Selected
position/velocity values at 0.000001-block precision and movement flags agree.

繁體：MC162通過12組原生對照：人類R／S斜向、倒退衝刺輸入、游泳、下潛、
鞘翅滑翔及持盾衝刺輸入。每組與真實ClientPlayerEntity比較35 tick，位置／
速度以百萬分之一格精度及移動旗標相等。

简体：MC162通过12组原生对照：人类R／S斜向、倒退冲刺输入、游泳、下潜、
鞘翅滑翔及持盾冲刺输入。每组与真实ClientPlayerEntity比较35 tick，位置／
速度以百万分之一格精度及移动标记相等。

```bash
02-minecraft-runtime/build.sh build
06-camera-runtime/build.sh build
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_player_reference.py --extended
```

EN: HumanInput applies keyboard-equivalent inputs at the player movement
boundary, including native sprint eligibility and item/sneak reductions.
Diagonal world vectors map back to keyboard components before native travel
normalizes them. Sneaking in water uses native downward input. Physics stays
in the original player implementation. This is a selected ability matrix.

繁體：HumanInput於玩家移動階段套用鍵盤等價輸入，包含原版衝刺資格與
物品／潛行減速。斜向世界向量轉回鍵盤分量，再由原版移動正規化；水中
潛行使用原版下潛輸入。物理由原版處理；此為選定能力矩陣。

简体：HumanInput在玩家移动阶段应用键盘等价输入，包含原版冲刺资格及
物品／潜行减速。斜向世界向量转回键盘分量，再由原版移动归一化；水中
潜行使用原版下潜输入。物理由原版处理；此为选定能力矩阵。

EN: Evidence: `fan-out/player-reference-extended/`; original five input defects:
`fan-out/mc162-input-gaps/`. The runner closes its hidden client and restores B.

繁體：上述目錄保存結果、軌跡及原五項缺陷；程式關閉隱藏客戶端並恢復B。

简体：上述目录保存结果、轨迹及原五项缺陷；程序关闭隐藏客户端并恢复B。
