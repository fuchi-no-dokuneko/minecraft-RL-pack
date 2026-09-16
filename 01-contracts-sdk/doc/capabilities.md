# Capabilities / 能力清單 / 能力清单

EN: Definitions in `config/content-config/capabilities` are packaged into the Fabric runtime and read by the MCP gateway. They describe twelve ActorAction adapters and frozen RGB observation. `GetCapabilities` returns active definitions, effective settings and the declared module composition. `--composition control` registers eight responsibilities and rejects RGB; `full` declares ten. These are runtime assembly profiles of the current delivery, not separate per-feature JARs.

繁體：共用內容設定中的能力定義由Fabric及MCP共用，涵蓋十二種角色適配動作與凍結RGB。查詢回傳啟用定義、有效設定及模組組合。控制組合登記八項責任並拒絕RGB；完整組合宣告十項。這是本交付的運行組合設定，並非每項功能獨立JAR。

简体：共享内容设置中的能力定义由Fabric及MCP共用，涵盖十二种角色适配动作与冻结RGB。查询返回启用定义、有效设置及模块组合。控制组合登记八项职责并拒绝RGB；完整组合声明十项。这是本交付的运行组合设置，并非每项功能独立JAR。

EN: MCP generates named actor tools with structured argument schemas. Each submits the same ActorAction through Step and preserves request/session identifiers. `SetFeature(shared_storage, enabled)` uses the existing storage switch; disabling removes its advertised capability and blocks transfers without deleting stock. Evidence: `fan-out/capabilities-native.json`, `fan-out/mcp-generated-capabilities.json`. Other feature switches, complete configuration schemas, environment/query tool generation and all six control sources remain incomplete.

繁體：MCP依定義產生具結構參數的具名工具，經共用Step提交動作，保留請求及會話。儲物功能開關沿用既有服務；停用會移除能力登記並拒絕交易，庫存保留。上述證據為原生與MCP實測。其他開關、完整設定schema、環境查詢工具產生及六種控制來源未齊。

简体：MCP按定义生成具有结构参数的命名工具，经共享Step提交动作，保留请求及会话。储物功能开关沿用既有服务；停用会移除能力登记并拒绝交易，库存保留。上述证据为原生与MCP实测。其他开关、完整设置schema、环境查询工具生成及六种控制来源未齐。
