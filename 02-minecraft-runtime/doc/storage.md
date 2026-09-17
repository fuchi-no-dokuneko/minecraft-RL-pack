# Shared storage / 共享儲物 / 共享储物

EN: `GetStorage` returns immutable pages using `snapshot_id`, `cursor` and `page_size` (1–256). A human R submits `storage` through its ActorAction; args contain `operation` (`deposit` or `withdraw`), `human_r_uuid` and `item` (item_id, count, components). A Step validates the complete batch before committing inventories and stock. `SetConfig` accepts `shared_storage_enabled`. Reset restores opening stock; normal server restart preserves stock and its switch. Native paged controls are tested; enchanted inventory reload passed. Full player coverage remains incomplete; see checkpoint-results.md.

繁體：`GetStorage` 以快照、游標及頁長取得一致分頁。人類R透過共用動作提交存入或取出、人物識別與物品資料；整批驗證後才提交庫存及背包。運行期可開關，Reset 恢復開局庫存，正常重啟保留庫存與開關。原生分頁介面已測，附魔背包重載已測，完整玩家覆蓋未完成。

简体：`GetStorage` 以快照、游标及页长取得一致分页。人类R通过共用动作提交存入或取出、人物标识与物品数据；整批验证后才提交库存及背包。运行期可开关，Reset 恢复开局库存，正常重启保留库存与开关。原生分页界面已测，附魔背包重载已测，完整玩家覆盖未完成。

EN: Evidence: `fan-out/storage-native.json`, `storage-pages.json`, `storage-restart.json`. Pagination covered 10,000 distinct component records of one item ID, not 10,000 registered IDs. Tests run with the platform venv and `src/test/live_storage*.py`; restart test follows a normal stop/start after the pages test.

繁體：證據包含競爭交易、元件保留、一萬筆分頁及重啟；一萬筆是同一物品ID的不同元件組合。

简体：证据包含竞争交易、组件保留、一万条分页及重启；一万条是同一物品ID的不同组件组合。
