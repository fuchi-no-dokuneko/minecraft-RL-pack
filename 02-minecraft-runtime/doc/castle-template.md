# Castle template / 城堡模板 / 城堡模板

EN: Snapshots expose castle_template: template ID, placement origin, ground height, entrance, center, half-open world bounds and structure count. This installed template uses origin [0,64,0], entrance [0.5,64,-5.5] and center [0.5,64,0.5]. Its 1,985 structure blocks are counted separately from the six foundation layers. Arbitrary template relocation is not implemented by this metadata change.

繁體：快照提供模板識別、貼入原點、地面高度、入口、中心、半開世界邊界及結構數。原點[0,64,0]、入口[0.5,64,-5.5]、中心[0.5,64,0.5]；1985個結構方塊與六層地基分開計數。本次新增資訊未提供任意搬移接口。

简体：快照提供模板标识、贴入原点、地面高度、入口、中心、半开世界边界及结构数。原点[0,64,0]、入口[0.5,64,-5.5]、中心[0.5,64,0.5]；1985个结构方块与六层地基单独计数。本次元数据未提供任意搬移接口。

EN: MC108 compares all 19,456 block records in each snapshot, across two baselines, two material substitutions and Reset: 97,280 records total. Both worlds have identical geometry; y58 is bedrock and y59–63 are stone, 1,024 blocks per layer. Stone bricks → oak planks → deepslate tiles preserve all structure coordinates and block properties; replacement counts are 1,985 each. Reset restores the entire baseline. Twenty seeded five-action routes reach the center.

繁體：MC108比較兩世界基準、兩次換材及重置共97280筆方塊資料；每層1024格，y58基岩、y59–63石頭。石磚換橡木再換深板岩磚，1985個結構座標及狀態不變，數量等於接口回覆；重置恢復全區，二十回合五動作路線全部成功。

简体：MC108比较两世界基准、两次换材及重置共97280条方块记录；每层1024格，y58基岩、y59–63石头。两次换材保持1985个结构坐标及状态，计数匹配接口；重置恢复全区，二十回合路线全部成功。

EN: Requirement 12 uses the user's two-world hardware limit, not the original three-world fixture. Run live_castle_geometry.py with the platform venv, then live_routes.py with the RL venv. Evidence: fan-out/castle-geometry-result.json, castle-*-pages.jsonl, castle-routes.json and mc108-validation.json.

繁體：需求12依使用者限制測兩世界，未宣稱原規格三世界；重現腳本及證據如上。

简体：需求12按用户限制测试两世界，不宣称原规格三世界；重现脚本及证据如上。
