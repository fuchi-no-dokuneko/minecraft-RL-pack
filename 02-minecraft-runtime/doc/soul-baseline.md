# Soul scenes / 靈魂石場景 / 灵魂石场景

EN: Opening configuration `initial_soul_stones` accepts up to 128 `{x,y,z,count}` entries inside the scoring region. Coordinates are finite and counts are positive integers; the total must fit a signed 32-bit resource count. Reset creates these native experience-orb-derived entities after restoring Actors. Their source is SCENE_BASELINE; initial resources are separate from death-generated production. The default list is empty.

繁體：開局initial_soul_stones接受計分區內最多128筆位置與正整數數量，總量不超過32位有號整數。Reset恢復角色後建立經驗球衍生實體，來源為SCENE_BASELINE，與死亡新產資源分開。預設為空。

简体：开局initial_soul_stones接受计分区内最多128笔位置和正整数数量，总量不超过32位有号整数。Reset恢复角色后建立经验球衍生实体，场景基准与死亡产出分开，默认为空。

EN: Region entity records include soul_count and attraction eligibility, radius, selected actor and distance when eligible. The query uses the same selector as native attraction: living allowed species, three-dimensional feet distance ≤10, then distance/actor UUID ordering. Queries do not advance physics. Persistence across a full process restart is still incomplete.

繁體：區域實體資料包含粒數、吸引資格、半徑、合資格目標與距離。觀测和物理共用活體物種、三維腳部距離≤10及身份排序規則，查詢不推進物理。程序重啟持久化仍未完成。

简体：区域实体资料包含数量、吸引资格、半径、目标及距离。查询和物理共用三维脚部距离≤10及身份排序，不推进物理。程序重启持久化仍未完成。

EN: `live_soul_boundaries.py` and `live_soul_water.py` cover boundary eligibility, pickup competition and a dry/wet channel comparison. Both passed against a native server: 9.9/10/10.1 blocks gave true/true/false, two actors collected exactly five souls, and water moved the orb while the dry control did not. Evidence: fan-out/soul-boundaries-native.json and soul-water-native.json.

繁體：原生邊界9.9／10／10.1格為真／真／假；兩角色共拾取五粒，水流位移而乾地不移，兩個腳本已通過。

简体：原生边界9.9／10／10.1格为真／真／假；竞争共拾取五粒，水流与干地对照通过。
