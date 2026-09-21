# Damage acceptance / 傷害驗收 / 伤害验收

EN: Requirement 34.1–34.3 PASS. Seven native source/ledger cases, shield accounting, weapon changes and burn restart/Reset passed. Each event checks required fields, actual health loss, source coverage and page totals. Full player parity remains requirement 27.

繁體：34.1至34.3通過。七組原生來源、護盾、換武器及燃燒重啟／重置通過；逐事件核對欄位、扣血、來源與分頁總和。完整玩家對照由27追蹤。

简体：34.1至34.3通过。七组原生来源、护盾、换武器及燃烧重启／重置通过；逐事件核对字段、扣血、来源与分页总和。完整玩家对照由27跟踪。

| Case / 案例 | Actual / 實際 / 实际 |
|---|---|
| Melee / 近戰 / 近战 | attack10; health5→0; damage5; instant death |
| Arrow / 箭矢 | damage8; launch bow retained after switching |
| Potion / 藥水 / 药水 | source and self damage; total18 |
| TNT | shooter + ally; total31.481221199035645 |
| Lives / 生命次數 / 生命次数 | same actor; lives1/2; damage5 each |
| Pages / 分頁 / 分页 | fixed snapshot; regional totals; Reset0 |
| Fire / 火焰 | inFire + delayed onFire; total7 |
| Shield / 護盾 / 护盾 | absorption−1; health20→20; ledger damage0 |
| Fire Aspect + Flame / 火焰附加與箭 / 火焰附加与箭 | each: one direct hit + three attributed burn hits |

EN: Evidence: fan-out/damage-acceptance/result.json and its seven traces, damage-absorption-result.json, fire-weapons-result.json, fire-reload-result.json. native-fire-origin.png is an inspected Minecraft GUI capture at tick95; fire-native-view.json records its API-controlled scene and camera. The original failure remains in fire-origin-before/.

繁體：上述結果、軌跡及原生截圖構成證據；截圖為API操作後的遊戲畫面，不聲稱鍵鼠施放測試。原始失敗另存保留。

简体：上述结果、轨迹及原生截图构成证据；截图为API操作后的游戏画面，不声称键鼠施放测试。原始失败另存保留。

EN: Commands and ignition coverage: [fire-origins.md](fire-origins.md). Status effects: [effect-results.md](effect-results.md). Unknown ignition sources remain explicit gaps.

繁體：重現及來源範圍見連結；未識別點燃來源保留缺口。

简体：复现及来源范围见链接；未识别点燃来源保留缺口。
