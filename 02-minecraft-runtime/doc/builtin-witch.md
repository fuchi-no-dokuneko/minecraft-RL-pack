# Built-in witch / 內建女巫 / 内建女巫

EN: The tracked witch keeps vanilla target selection and ranged-attack cadence. At that attack boundary, stocked training potions are considered in COMMAND, REVIVE, SUMMON order. Eligibility uses the intended target's feet position; the actual collision position determines the effect. Vanilla drinking continues. External control suppresses autonomous attacks.

繁體：女巫保留原版索敵與遠程攻擊時機，在攻擊邊界按指揮、復活、召喚順序檢查庫存及適用條件。預判使用目標腳部位置，效果依實際碰撞位置執行。原版自身飲用保留，外部接管停止自主投藥。

简体：保留原版索敌与攻击时机，按指挥、复活、召唤检查库存及条件。预判使用目标脚部位置，效果依实际碰撞位置执行；外部接管停止自主投药。

EN: COMMAND requires a living R monster in range. REVIVE uses the shared revival validator, including species activation and position clearance. SUMMON checks enabled candidates and enough legal positions. Selection consumes no resources; the common cast handler creates the projectile and deducts one bottle. Built-in throws have controller=BUILTIN and an empty API request ID, plus a BUILTIN_POTION_DECISION event.

繁體：指揮需範圍內存活R怪物；復活共用物種及位置資格檢查；召喚需有效候選與足夠站立格。選擇本身不扣資源，共用投擲處理器扣一瓶並建立投射物。內建事件標示BUILTIN，API請求ID為空。

简体：指挥检查存活R怪物，复活共用物种及位置检查，召唤检查候选与站立格；共用投掷处理器扣一瓶。内建事件标示BUILTIN，API请求ID为空。

EN: Native cases passed all three choices, empty stock, no candidates, external wait, disabled/blocked revival and the existing revival/potion/healing regressions. Evidence: `fan-out/builtin-witch-refinement-20260917/` and `fan-out/builtin-witch-*.json`. Full moving-target/obstacle and command-period combat parity remain open. The inherited gravity/speed use deterministic shared launch input rather than vanilla random scatter.

繁體：三種選擇、空庫存、無候選、外部等待、停用及受阻復活、既有投藥回歸已實測通過。移動目標、障礙與指揮期間戰鬥對照仍待驗；共用發射方向為確定輸入，未套原版隨機散布。

简体：上述原生案例通过；移动目标、障碍与指挥期间战斗对照待验。发射方向采用确定输入，未套原版随机散布。
