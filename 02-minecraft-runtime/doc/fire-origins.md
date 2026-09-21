# Burn origins / 燃燒來源 / 燃烧来源

EN: Delayed onFire damage previously lost its origin after leaving a fire block. The preserved failure is `fan-out/fire-origin-before/`. Native entity NBT now carries the ignition evidence, including source actor/life and the weapon at ignition. Fire Aspect and Flame retain this evidence after switching weapons.

繁體：角色離開火焰後的延遲傷害原本失去來源；失敗保存在上述目錄。原生實體 NBT 現保存點燃來源、角色生命次數及當時武器，換武器後仍使用原證據。

简体：角色离开火焰后的延迟伤害原本丢失来源；失败保存在上述目录。原生实体 NBT 现保存点燃来源、角色生命次数及当时武器，换武器后仍使用原证据。

EN: Environmental fire/lava contact, enchantment ignition, burning arrows and zombie ignition have native adapters. A rejected arrow hit restores the prior fire evidence with vanilla fire ticks. Extinguishing clears evidence; an untracked ignition remains unresolved instead of being assigned a fabricated attacker.

繁體：原生適配涵蓋環境火焰、熔岩、附魔、火箭及殭屍點燃。箭矢命中遭拒絕時恢復原有燃燒紀錄；熄滅清除紀錄，未知來源保留未解析狀態。

简体：原生适配涵盖环境火焰、熔岩、附魔、火箭及僵尸点燃。箭矢命中遭拒绝时恢复原有燃烧记录；熄灭清除记录，未知来源保留未解析状态。

EN: Reproducers under `03-control-platform/src/test`: `live_damage_matrix.py`, `live_fire_weapons.py`, `live_fire_reload.py`, `live_damage_absorption.py`. Run with the platform Python environment and its test directory on PYTHONPATH. These use the native worlds and ordinary actor actions. Evidence reports determine acceptance.

繁體：重現程式使用平台 Python、原生世界及角色操作；驗收以執行結果為準。護盾減量與實際生命扣量分開記錄。

简体：复现程序使用平台 Python、原生世界及角色操作；验收以执行结果为准。护盾减量与实际生命扣量分别记录。
