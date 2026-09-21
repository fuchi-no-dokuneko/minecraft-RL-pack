# Module acceptance / 模組驗收 / 模块验收

EN: Requirement02's three acceptance cases pass in MC131. World A uses the
control composition (8 responsibilities, 15 capabilities); B uses full
(10 responsibilities, 18 capabilities). Both register READY. Platform
capabilities and 38 effective settings equal each world's native declaration.
Disabling A's shared storage reduces its capabilities to14 while B remains18;
stock survives and a rejected transfer changes no state.

繁體：MC131通過需求02三項驗收。A為八項責任、15項能力的控制組合，
B為十項責任、18項能力的完整組合，皆登記就緒。平台能力及38項設定
等於原生宣告；A停用儲物後能力14，B仍18，庫存及拒絕交易狀態正確。

简体：MC131通过需求02三项验收。A为八项职责、15项能力的控制组合，
B为十项职责、18项能力的完整组合，均登记就绪。平台能力及38项设置
等于原生声明；A停用储物后能力14，B仍18，库存及拒绝交易状态正确。

EN: Gym, MCP and real keyboard input use the same updated occupied-position
revival rule. Blocked and clear cases match codes, life counts, health,
event ticks and impact positions. See
[revival evidence](../../02-minecraft-runtime/doc/revival-sources.md).
Eight/ten describe responsibilities within the seven installable applications;
this does not claim independent feature JARs or every possible runtime toggle.

繁體：三來源共用更新後的位置判定，受阻及成功結果、生命、tick及命中
位置相等。八／十指七個安裝應用中的責任邊界，未宣稱每項獨立JAR或
所有運行期開關均完成。

简体：三来源共用更新后的位置判定，受阻及成功结果、生命、tick及命中
位置相等。八／十指七个安装应用中的职责边界，未宣称每项独立JAR或
所有运行期开关均完成。

Evidence / 證據 / 证据: `fan-out/capability-matrix-result.json`,
`fan-out/revive-source-parity-result.json`, `fan-out/mc131-validation.json`.
Run `03-control-platform/src/test/live_capability_matrix.py` using its venv
after launching A with `--composition control` and B with `--composition full`.
原生鍵鼠重放順序見上述文件。原生键鼠重放顺序见上述文档。
