# Shared storage / 共享儲物櫃 / 共享储物柜

EN: Requirement 30 now has a native 10,000-kind test. StorageItems registers 10,000 distinct Item IDs only in the separate probe JAR when storage-probe.enabled exists in that instance. Production runtime content is unchanged. Each stack carries its ordinal component; this proves distinct registered kinds in addition to earlier component-variant coverage.

繁體：需求30新增一萬種原生物品驗收。獨立探針JAR只在該實例有storage-probe.enabled時登記10000個不同Item ID，正式內容不變；每疊附序號資料元件，補足舊測試僅驗資料變體的缺口。

简体：需求30新增一万种原生物品验收。独立探针JAR仅在实例有storage-probe.enabled时注册10000个不同Item ID，正式内容不变；每叠带序号数据组件，补足旧测试只有数据变体的缺口。

EN: Three independent clients read the same shared_storage_id and all 10,000 stacks in 40 pages each. Two human actors compete for one item: exactly one succeeds and the total inventory increase is one. Disabled storage rejects withdrawal, preserves 9,999 remaining kinds and survives a JVM restart with the withdrawn item still in its owner's inventory. Reset restores all 10,000 initial kinds, enabled=true and empty actor inventories. Every page retains its snapshot identity.

繁體：三個獨立客戶端各讀40頁，共用儲物櫃識別及一萬疊資料相等。兩人競爭一件只有一次成功；停用拒絕取物並保留9999種。JVM重啟保留物資及持有人背包；Reset恢復一萬種初始物資、啟用狀態及空背包，各分頁快照身份一致。

简体：三个独立客户端各读40页，共用储物柜标识及一万叠数据相等。两人竞争一件只有一次成功；停用拒绝取物并保留9999种。JVM重启保留物资及持有人背包；Reset恢复一万种初始物资、启用状态及空背包，各分页快照身份一致。

EN: The runner pauses A, uses one probe, then restores A. B keeps its GUI, episode, tick and actors unchanged; at most two JVM worlds run. Reproduce from root: build runtime, then run src/test/live_storage_kinds.py with the platform venv and PYTHONPATH=03-control-platform/src/test. Evidence: fan-out/storage-kinds/result.json, registered-items.json, six page transcripts and console.log. Native GUI evidence remains in native-storage-result.json and native-storage-handoff.json.

繁體：測試暫停A、運行一探針後恢復A；B的GUI、回合、tick及角色不變，同時最多兩個世界。重現及證據如上，原生GUI證據另存。

简体：测试暂停A、运行一个探针后恢复A；B的GUI、回合、tick及角色不变，同时最多两个世界。重现与证据如上，原生GUI证据另存。
