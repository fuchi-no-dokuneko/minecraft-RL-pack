# XP replay / 經驗球重播 / 经验球重放

EN: The full-system fixture differed at tick 531: PLAY had three native XP orbs, while SPRINT had two. Minecraft 1.21.1 partitions merges using `(entityId - seed) % 40`. Network IDs change across resets and cannot identify a reproducible simulation partition.

繁體：全系統測試在tick531出現差異：PLAY有三個原版經驗球，SPRINT只有兩個。1.21.1以實體網絡ID與種子差的40餘數判斷合併；ID跨Reset改變，不能作重播分組。

简体：全系统在tick531出现经验球数量差异。原版合并依据网络ID的40余数，但ID跨Reset改变，无法用于可重复的模拟分组。

EN: ExperiencePhase assigns a seeded merge partition in the managed Overworld and persists it and tick age in NBT. Both native merge predicates use the partition; proximity, value, counts, physics and pickup remain native. Unmanaged worlds keep their network-ID behavior. SystemTrace now compares each native orb's value, count, age and partition as well as motion. This is a reproducibility adaptation, not a claim that vanilla allocation IDs stay identical.

繁體：ExperiencePhase於受管主世界建立種子化分組，連同tick年齡保存於NBT。兩個原版合併判定使用分組，距離、經驗值、數量、物理及拾取沿用原生。其他世界保留網絡ID行為。重播亦比較每球的值、數量、年齡、分組及運動。

简体：受管主世界的合并分组由回合随机流产生，随tick年龄持久化。保留原版距离、数值、计数、物理和拾取规则；其他世界使用原行为。轨迹同时比较经验球状态与运动。这属于重放适配，并非声称网络ID一致。

EN: Run the reference manifest's live_system_replay.py after building runtime and probe JARs. Failed and repaired attempts remain separate under the dated UAT evidence.

繁體：建置runtime及probe後執行live_system_replay.py；失敗與修正後證據分開保存。

简体：构建后执行完整系统重放；保留失败与修复后的独立记录。
