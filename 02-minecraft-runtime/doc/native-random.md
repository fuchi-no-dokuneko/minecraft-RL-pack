# Native randomness / 原生亂數 / 原生随机

EN: Same-seed Reset originally produced different native loot counts and item velocities; later trajectories diverged after a creeper explosion. The 1000-tick replay retains all collected items and positions when checking these differences.

繁體：原本同種子Reset產生不同原生掉落數量與初速，苦力怕爆炸後軌跡亦不同；千tick重播保留全部採集物品及位置作比較。

简体：原本同种子Reset的掉落数量与初速不同，苦力怕爆炸后轨迹也有差异；重放保留全部采集物品与位置。

EN: Registered actors' native loot tables receive a seed from an episode stream keyed by actor/life. Explicit native loot seeds retain precedence. Native item motion and block loot use separate episode streams. Item resting updates use a saved four-tick phase instead of network-ID allocation. Actor-owned explosions seed native ray strength, block effects and fire through separate actor/life streams. Overworld random state is reset from the episode seed before rebuilding the scene. Experience-orb constructors also receive an episode seed. Loot and physics formulas remain native.

繁體：已登記角色的原生掉落按角色及生命次數取得回合種子，明示原版種子優先。物品初速、方塊掉落及爆炸使用獨立亂數流；靜止物品的四tick相位及年齡保存於NBT；重建場景前按回合種子重設主世界亂數。經驗球建構亦取得回合種子；公式沿用原生。

简体：角色与方块掉落、物品初速及爆炸使用独立回合随机流；静止物品的四tick相位与年龄保存于NBT，显式原版种子优先；场景重建前重设主世界随机状态。经验球构造也取得回合种子；公式沿用原生。

EN: The named streams use the existing checkpointed Randoms service. This change does not qualify full native RNG persistence, every dimension, environmental explosions or every vanilla mechanic. Replay commands and fixture settings are in [system-replay.md](system-replay.md).

繁體：具名亂數流使用既有持久化Randoms服務；完整原生亂數持久化、所有維度、環境爆炸及全部原版機制未由此驗收。指令設定見重播文件。

简体：具名随机流采用既有Randoms持久化；完整原生随机状态、所有维度、环境爆炸及全部机制未验收，命令设置见重放文档。

EN: Source/death UUIDs in comparison are mapped to their logical actor/life. Raw evidence retains original IDs. A differing gameplay value still fails the comparison.

繁體：比較時將死亡來源UUID映射至邏輯角色生命次數，原始證據保留識別碼；玩法值不同仍判FAIL。

简体：比较时将死亡来源UUID映射到逻辑角色生命次数，原始证据保留标识；玩法值不同仍判FAIL。
