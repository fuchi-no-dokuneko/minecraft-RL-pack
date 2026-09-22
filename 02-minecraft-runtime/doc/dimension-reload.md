# Dimension restore / 維度恢復 / 维度恢复

EN: Actor checkpoints preserve dimension. Restore creates mobs and server players
in that world and preloads saved actor/projectile chunks before READY. Restore
tickets belong to this runtime and are released at the next scene baseline.

繁體：角色存檔保存維度；恢復在相應世界建立怪物及服務端玩家。READY前載入
角色及投射物所在區塊；恢復票券由本模組持有，在下一次場景基準時釋放。

简体：角色存档保存维度；恢复在对应世界建立怪物和服务端玩家。READY前加载
角色及投射物区块；本模块的恢复票券在下次场景基准时释放。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_dimension_reload.py
```

EN: Native PASS: a Nether witch, dead targets in two dimensions, a Nether human
with 17 diamonds and a flying REVIVE potion survived clean reload with identical
tick, episode, identity, position and saved state. Nine further ticks produced one
potion hit and one Nether resurrection; the same-coordinate Overworld corpse
remained dead. Evidence: `fan-out/dimension-reload/`. World B is restored afterward.

繁體：原生測試通過：地獄女巫、兩維度死亡目標、攜17鑽石的人類及飛行復活藥水
乾淨重啟後，tick、回合、身份、位置及存檔狀態相等。再推進9 tick只命中及復活
一次，主世界同座標死亡者不變。證據在上述目錄；測試後恢復世界B。

简体：原生测试通过：地狱女巫、两维度死亡目标、带17钻石的人类及飞行复活药水
重启后状态相等。再推进9 tick只命中及复活一次，主世界同坐标目标仍死亡。
证据在上述目录；测试后恢复世界B。
