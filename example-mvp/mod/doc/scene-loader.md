Scene loader / 場景載入 / 场景载入

`./run-python -m lab.scenario b` stops instance B, copies the YAML world
baseline, starts Fabric, verifies the declared template SHA-256 and pastes
two Sponge v3 buildings through WorldEdit. Roads, redstone and spawn boxes
come from the same YAML. Round-trip exports use evidence paths and preserve
the canonical template.

載入器依 YAML 關服還原世界，驗證模板雜湊並以 WorldEdit 貼入兩棟建築。
道路、紅石及生成區也由 YAML 定義；匯出測試使用證據路徑，保留基準模板。
加载器依 YAML 关服还原世界，验证模板哈希并以 WorldEdit 粘贴两栋建筑。
道路、红石及生成区也由 YAML 定义；导出测试使用证据路径，保留基准模板。

`./run-python tools/test-scene-loader.py` completed two cold restores after
modifying a block and Actor position. Selected block/container and Actor
states matched. Corrupt schematic import returned `SCHEMATIC_ERROR` and
preserved the world state. Recorded restore/start times: 73.71 and 66.75 s;
baseline disk bytes: 3,530,726.

修改方塊與角色位置後，兩次冷還原的選定狀態一致；損壞模板回報格式錯誤，
世界狀態未改變。耗時及模板貼入事件皆已記錄。
修改方块与角色位置后，两次冷还原的选定状态一致；损坏模板回报格式错误，
世界状态未改变。耗时及模板粘贴事件均已记录。

Evidence / 證據 / 证据:
`evidence/commands/1788803381668571796-yaml-template-world-reset.json`,
`evidence/scenario/`, `evidence/schematic/`.
