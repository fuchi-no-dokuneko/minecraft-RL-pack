# Training textures / 訓練貼圖 / 训练贴图

EN: `resource_pack_id` accepts `vanilla` or `training`. The built-in training pack replaces gold-block, diamond-block/item and witch textures with original procedural checker palettes. `src/main/resource_assets.py` creates the three PNGs; no external artwork is copied. Vanilla geometry and server rules remain shared. UAT and training use separate native JVMs and resource managers; the training window starts hidden with VSync disabled.

繁體：resource_pack_id 接受 vanilla 或 training。內建訓練包以自有程序棋盤色盤替換金方塊、鑽石方塊物品及女巫貼圖；上述腳本產生三張 PNG，未複製外部圖像。模型幾何及伺服器規則共用。UAT 與訓練使用獨立原生 JVM 及資源管理器；訓練視窗啟動時隱藏並停用 VSync。

简体：resource_pack_id 接受 vanilla 或 training。内置训练包以自有程序棋盘色盘替换金方块、钻石方块物品及女巫贴图；上述脚本生成三张 PNG，未复制外部图像。模型几何及服务器规则共用。UAT 与训练使用独立原生 JVM 及资源管理器；训练窗口启动时隐藏并停用 VSync。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_resources.py
```

EN: Native evidence in `fan-out/resource-isolation-results.json` and `resource-*.png` covers three appearance changes, fixed world state at tick 1, UAT pose/pack switching and preserved training settings. Unknown pack IDs are rejected. Corrupt installed assets, complete observer parity and long capacity tests remain separate gaps. Registration follows Fabric's built-in pack API; this project uses the locally installed API implementation.

繁體：上述證據涵蓋三類外觀變更、tick 一的固定世界狀態、UAT 視角及資源切換與訓練設定保留。未知資源 ID 遭拒絕。已安裝資產損毀、完整觀察端一致性及長時間容量仍待驗收。

简体：上述证据涵盖三类外观变更、tick 一的固定世界状态、UAT 视角及资源切换与训练设置保留。未知资源 ID 被拒绝。已安装资产损坏、完整观察端一致性及长时间容量仍待验收。

[Fabric ResourceManagerHelper](https://maven.fabricmc.net/docs/fabric-api-0.76.0%2B1.19.2/net/fabricmc/fabric/api/resource/ResourceManagerHelper.html)
