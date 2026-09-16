# Human progress / 人類進度 / 人类进度

EN: `GetAdvancements(actor_uuid, advancement_id?, cursor?, page_size?)` reads the native player tracker on the game thread. Humans R/S are supported; witches return `ACTOR_KIND_UNSUPPORTED`. Criterion/completion ticks and reward event IDs belong to the logical actor. The data-pack `mc:soul_trade` criterion grants five native experience points on the first successful outgoing trade. Vanilla conditions and rewards remain native.

繁體：`GetAdvancements` 在遊戲執行緒讀取原版玩家成就。支援人類R/S，女巫回覆能力限制。條件、完成tick及獎勵事件歸屬個體。資料包交易成就首次成功轉出靈魂石時獎勵五點原版經驗；原版條件及獎勵沿用原實作。

简体：`GetAdvancements` 在游戏线程读取原版玩家成就。支持人类R/S，女巫返回能力限制。条件、完成tick及奖励事件归属个体。数据包交易成就首次成功转出灵魂石时奖励五点原版经验；原版条件及奖励沿用原实现。

EN: Human R `player_interact/respawn` uses native `PlayerManager.respawnPlayer`, preserving the player profile, advancement tracker and control session. It creates a new server-player object under the same player UUID and increments life_index. Native death drops apply. Fresh births/reset use fresh profiles. Evidence: `fan-out/advancements-native.json`. Full restart identity persistence, nonempty advancement baselines, all vanilla conditions and manual GUI controls remain incomplete.

繁體：人類R的重生操作使用原版玩家管理器，保留玩家身份、成就與控制會話；建立新玩家物件，玩家UUID保留，生命次數增加。死亡掉落沿用原版。出生及Reset使用新玩家身份。證據見上述JSON；跨程序身份持久化、非空成就基準、完整原版條件及人工介面尚未完成。

简体：人类R的重生操作使用原版玩家管理器，保留玩家身份、成就与控制会话；建立新玩家对象，玩家UUID保留，生命次数增加。死亡掉落沿用原版。出生及Reset使用新玩家身份。证据见上述JSON；跨进程身份持久化、非空成就基准、完整原版条件及人工界面尚未完成。
