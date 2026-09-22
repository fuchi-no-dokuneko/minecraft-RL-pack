# Player items / 玩家物品 / 玩家物品

EN: MC161 passes eight cases for ordinary `ServerPlayerEntity`, Human R and
Human S: survival template, crafting input/result, damaged armor equip/unequip,
container transfer/close and dropping. All selected screen slots, cursor items,
components, health, food, attributes, permissions and experience agree.
Four oak planks produce a crafting table; armor retains damage 7.

繁體：MC161八組案例通過，對照普通服務端玩家與人類R／S：生存模板、合成輸入
及結果、帶耐久損耗防具的裝卸、容器轉移及關閉、丟物。選定槽位、游標物品、
資料元件、生命、食物、屬性、權限及經驗均相等；四木板合成工作台，防具保留
七點耐久損耗。

简体：MC161八组案例通过，对照普通服务端玩家与人类R／S：生存模板、合成输入
及结果、带耐久损耗防具的装卸、容器转移及关闭、丢物。选定槽位、光标物品、
数据组件、生命、食物、属性、权限及经验均相等；四木板合成工作台，防具保留
七点耐久损耗。

```bash
02-minecraft-runtime/build.sh build
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_player_items_reference.py
```

EN: The reference calls native menu operations; R/S use the shared player-item
handler. S is exercised through its internal player layer, not external Actor
control. Operations run at a frozen management boundary, tick 0. This is an
inventory/template comparison, not a physical-tick or client-packet test.
The reference uses an in-process connection; game items and recipes are native.

繁體：參考玩家呼叫原版選單操作，R／S呼叫共用物品處理器；S使用內部玩家層。
操作位於凍結管理邊界tick0，驗證背包及模板，不宣稱物理tick或客戶端封包
對照。參考連線位於同一程序，遊戲物品與合成配方使用原生實作。

简体：参考玩家调用原版菜单操作，R／S调用共用物品处理器；S使用内部玩家层。
操作位于冻结管理边界tick0，验证背包及模板，不宣称物理tick或客户端封包
对照。参考连接位于同一进程，游戏物品与合成配方使用原生实现。

EN: Local evidence: `fan-out/player-items-reference/player_items-result.json`
and its launch/console records. B is restored after the test; A is independent.

繁體：本機證據包含上述結果及啟動／日誌；測試後恢復B，A獨立運行。

简体：本机证据包含上述结果及启动／日志；测试后恢复B，A独立运行。
