# Item extension / 物品擴充 / 物品扩展

The executed prototype contains one gun, ammo, vest, turret, regulator and gun
recipe. Item IDs and textures/models are under `mod/src/main/resources`;
registry entries and maximum durability are in `Registry.java`.
The regulator reads multiplier, duration_ticks, region, sources and overlap
from `items.json` plus item data. Gun and turret constants currently remain
in Java; editing their descriptive JSON alone does not change combat.

實測原型包含槍、彈藥、背心、砲台、生成調節物品及槍配方。
物品 ID、貼圖與模型位於 resources；註冊與最大耐久位於 Registry。
調節物品讀取 JSON 與物品資料的倍率、持續 tick、區域及來源。
槍與砲台數值目前仍由 Java 控制；只改描述 JSON 不會改變戰鬥。

实测原型包含枪、弹药、背心、炮台、生成调节物品及枪配方。
物品 ID、贴图与模型位于 resources；注册与最大耐久位于 Registry。
调节物品读取 JSON 与物品数据的倍率、持续 tick、区域及来源。
枪与炮台数值目前仍由 Java 控制；只改描述 JSON 不会改变战斗。

Extension points / 擴充點 / 扩展点:

| Part / 部分 | Files / 檔案 / 文件 |
|---|---|
| Registry / 註冊 / 注册 | `Registry.java`, `Loadout.java` |
| Recipe / 配方 | `data/minecraft_rl/recipe/gun.json`, `InventoryActions.java`, `InventoryCheck.java` |
| Combat / 戰鬥 / 战斗 | `Combat.java`, `Bullet.java`, `Turret.java` |
| Identity / 身分 / 身份 | `ItemState.java`, `DropLedger.java` |
| Region item / 區域物品 / 区域物品 | `RegulatorConfig.java`, `RegionEffects.java` |

New items need an ID, stack limit, durability, recipe, resource mapping and
server validation. New weapon rules need range, damage, ammo ID, cooldown
ticks and projectile behavior. Extend the live item/combat/serialization
experiments when adding a type.

新增種類需補 ID、堆疊、耐久、配方、資源映射與伺服器驗證；武器另需
射程、傷害、彈藥與 tick 冷卻，並擴充物品、戰鬥與保存實驗。
新增种类需补 ID、堆叠、耐久、配方、资源映射与服务器验证；武器另需
射程、伤害、弹药与 tick 冷却，并扩展物品、战斗与保存实验。
