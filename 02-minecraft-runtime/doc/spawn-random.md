# Spawn randomness / 生成亂數 / 生成随机数

EN: The MC064 native search probe traced the tick99 path difference to unequal follow ranges. The same creeper had15.950171 versus16.289; a zombie had35.624718 versus37.886475. Position, target and inputs matched. Original evidence: `fan-out/system-replay-world-random/` and its `path-search-*.jsonl`.

繁體：MC064原生搜尋探針把tick99路徑差異定位至索敵距離不同。同一苦力怕為15.950171與16.289，殭屍為35.624718與37.886475；位置、目標及輸入相同。原始證據保留於上述目錄。

简体：MC064原生搜索探针把tick99路径差异定位至索敌距离不同。同一苦力怕为15.950171与16.289，僵尸为35.624718与37.886475；位置、目标及输入相同。原始证据保留于上述目录。

EN: Native `MobEntity.initialize` samples its follow-range modifier and handedness from `ServerWorldAccess.getRandom()`. Seeding the entity alone leaves those draws dependent on unrelated world draws. `ActorSpawn` scopes world-random access during initialization to a seed drawn from `actor_spawn:<actor_uuid>`. The original native initializer and distributions remain in use.

繁體：原生Mob初始化從世界亂數抽索敵修飾與慣用手；只設定實體種子無法隔離其他世界抽樣。ActorSpawn在初始化期間，以角色命名序列取得種子並接管世界亂數存取；仍呼叫原生初始化及分布。

简体：原生Mob初始化从世界随机数抽取索敌修饰与惯用手；只设实体种子无法隔离其他世界抽样。ActorSpawn在初始化期间以角色命名序列取得种子并接管世界随机数访问；仍调用原生初始化及分布。

EN: The scope applies on the calling thread to that world and restores in `finally`; ordinary world access keeps its existing RNG. Reset clears named streams; existing checkpoint serialization includes them. Whole-system replay also compares follow range and handedness. This change alone does not certify all native RNG persistence or complete C4 Reset; see [replay results](system-results.md).

繁體：作用域僅限呼叫執行緒及該世界，finally必定恢復；一般世界存取保留原亂數。Reset清除命名序列，既有存檔亦包含此序列。重播新增比較索敵距離與慣用手；完整亂數持久化及C4仍須另驗。

简体：作用域仅限调用线程与该世界，finally必定恢复；普通世界访问保留原随机数。Reset清除命名序列，既有存档亦包含该序列。重放新增比较索敌距离与惯用手；完整随机数持久化及C4仍需另验。
