# Human rendering results / 人類渲染結果 / 人类渲染结果

EN: PASS for the tested human clocks and RGB consistency. Six reset frames, two paused frames and two moving/paused frames were captured by the native client. Every repeat comparison had zero changed pixels, with fresh entity UUIDs and unchanged logical identities.

繁體：已測人類時鐘與RGB一致性PASS。原生客戶端取得六張重置圖、兩張等待圖及兩張走路／等待圖；各組重複比較皆0像素差異，實體UUID更新而邏輯身份保留。

简体：已测人类时钟及RGB一致性PASS；六张重置图、两张等待图及两张走路／等待图，重复比较均0像素差异，新实体UUID与原逻辑身份并存。

| Check / 核對 / 核对 | Actual / 實測 / 实测 |
|---|---|
| R/S three Reset runs / 三次重置 | each tick 0; RGB difference 0 |
| Frozen wait / 凍結等待 / 冻结等待 | 1.2 wall seconds per image pair; tick and pixels unchanged |
| Walking / 走路 / 走路 | tick 10; limb speed 0.82816523; phase 5.1609592 |
| Age / 年齡 / 年龄 | R/S Step quotas 1/10/100 → ages 1/11/111 |
| Server frozen wait / 伺服器凍結 / 服务器冻结 | 2 wall seconds; age, pose, velocity, hunger and update counts unchanged |
| Reset / 重置 / 重置 | age and simulation_updates return to 0 |

EN: `fan-out/human-appearance-final.json` contains frame identity, textures, model type, source age and native limb state. `human-age-quota-result.json` and corresponding logs contain server values. `human-age-advancements-regression.log` records native advancement, handoff, respawn and Reset regression. The PC capture `fan-out/human-animation-final.png` was visually inspected with Minecraft on the left and btop on the right.

繁體：上述檔案保存影格、皮膚、模型、年齡、肢體及伺服器值；成就交接重生回歸亦通過。PC截圖已目視核對，左邊Minecraft、右邊btop。

简体：上述文件保存影格及服务器实值，成就交接重生回归通过；PC截图已目视核对并保留游戏和btop。

EN: Earlier failures remain in `human-appearance-before.json`, `human-appearance-age-drift/` and `human-appearance-fixed.json`. The last showed up to 6,772 changed limb pixels after skins were stable. Copying native limb speed, previous speed and phase resolved that case. This fixture does not qualify mounted/swimming animation, all player abilities, all scene images or observer parity.

繁體：保留三階段失敗證據；皮膚固定後仍曾有6772肢體像素差異，補齊原生速度、前次速度及相位後通過。未宣稱騎乘、游泳、完整玩家能力、全場景圖片及觀察者對照完成。

简体：保留三阶段失败证据；补齐原生肢体状态后通过，骑乘游泳、完整玩家能力及全场景一致性尚未验收。
