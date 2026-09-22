# Settings description / 設定描述 / 设置描述

EN: `GetCapabilities.configuration_schema` describes every effective gameplay
setting with JSON Schema 2020-12. Java and Python assemble the same packaged
definitions. Each field names its owning module and `x-apply`: BOUNDARY changes
apply at the management boundary; RESET changes require a new episode.

繁體：GetCapabilities.configuration_schema以JSON Schema描述全部有效玩法設定。
Java與Python組合同一組定義；每欄列出責任模組及生效方式：BOUNDARY在管理
邊界提交，RESET須建立新回合。

简体：GetCapabilities.configuration_schema用JSON Schema描述全部有效玩法设置。
Java和Python组合同一定义；每项标明责任模块及生效方式，BOUNDARY在管理
边界提交，RESET须建立新回合。

EN: Native services remain responsible for registry IDs, ordered AABB bounds,
unique region/threshold keys, integral game ticks, weighted totals and world
conditions. The schema documents these constraints; it does not replace the
server's checks. Instance ports/distances and camera poses retain their own
interfaces. Shared-storage settings remain visible while disabled so stock can
be inspected and the feature reactivated.

繁體：登記ID、AABB次序、唯一區域／門檻、整數遊戲tick、權重總和及世界條件
仍由原生服務檢查；schema記錄約束。實例端口／視距與鏡頭位置使用原有接口。
儲物功能停用時保留設定描述，方便查詢存量與重新啟用。

简体：登记ID、AABB顺序、唯一区域／门槛、整数游戏tick、权重总和及世界条件
仍由原生服务检查。实例端口／视距和镜头位置使用原接口；储物停用时仍可
查询其设置和重新启用。

EN / 繁 / 简: Reproduction / 重現 / 复现:
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_capability_matrix.py`

EN: Test checks both eight- and ten-module worlds, shared-storage activation,
independent world state, advertised capabilities and exact Java/Python schemas.
Actual result is stored in `fan-out/capability-matrix-result.json`.

繁體：測試核對八／十模組世界、儲物開關、世界隔離、能力及Java／Python定義；
實際結果存於上述路徑。

简体：测试核对八／十模块世界、储物开关、世界隔离、能力及Java／Python定义；
实际结果存于上述路径。
