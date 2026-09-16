# Self abilities / 自身能力 / 自身能力

EN: `use_self_ability` accepts the vanilla potion IDs minecraft:healing, minecraft:water_breathing, minecraft:fire_resistance and minecraft:swiftness. It checks the witch's native health, water, fire or distant-target condition. Drinking already active returns COOLDOWN; an unmet condition returns ABILITY_UNAVAILABLE. Human Actors are rejected. The shared capability generates the MCP tool `actor_use_self_ability`; native R requests healing.

繁體：共用動作接受原版治療、水肺、抗火與迅捷藥水ID，檢查女巫生命、水域、火焰或遠距目標條件。飲用中回傳COOLDOWN，條件未滿回傳ABILITY_UNAVAILABLE，人類無此能力。MCP工具由能力表產生，原生R鍵請求治療。

简体：共用动作接受原版治疗、水肺、抗火及迅捷ID，检查原版条件。饮用中回传COOLDOWN，条件未满回传ABILITY_UNAVAILABLE；原生R键请求治疗，MCP工具由能力表生成。

EN: The adapter equips the vanilla potion and initializes its native drink timer and speed penalty. WitchEntity subsequently consumes it, applies effects and removes the penalty on game ticks. Training COMMAND/REVIVE/SUMMON inventory is independent. Explicit control replaces the random decision to start drinking; passive effects and in-progress drinking remain native. Native API and HTTPS MCP healing tests passed, including frozen timers, cooldown, unchanged training stock and idempotent retries. Native R/F7 GUI healing passed with a visually checked screenshot. The other three drinking conditions remain pending.

繁體：適配器裝上原版藥水、設定原版飲用計時及速度減益，後續消耗、效果與減益清除由WitchEntity依遊戲tick執行。三種訓練藥水庫存獨立。外部動作取代隨機飲用決策，API與HTTPS MCP治療、凍結計時、冷卻、訓練庫存及重送已通過；原生R/F7治療與截圖已核對；其他三種飲用條件待驗。

简体：适配器启动原版饮用计时与减速，后续效果由WitchEntity按游戏tick执行。三种训练药水库存独立；显式动作取代随机决策，API与MCP治疗、冻结、冷却、库存及重送通过；原生R/F7及截图已核对；其余三种条件待验。
