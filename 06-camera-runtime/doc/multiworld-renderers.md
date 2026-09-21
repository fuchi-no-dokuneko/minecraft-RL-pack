# Renderers / 渲染端 / 渲染端

EN: Each native renderer context owns a process record, game directory, camera identity, frame relay and resource-pack state. `uat` remains the visible native GUI. Other contexts use hidden windows and distinct `Render_<context>` observer names. Names accept 1–9 lowercase letters, digits, `_` or `-`, keeping native usernames within 16 characters and paths inside the module.

繁體：每個原生渲染端獨立持有程序、遊戲目錄、鏡頭、影格中繼及資源包。uat保留可見GUI；其餘使用隱藏視窗及獨立觀察者。名稱限制1至9字元，避免路徑越界及玩家名超長。

简体：每个原生渲染端独立持有进程、游戏目录、镜头、影格中继和资源包。uat保留可见GUI；其他使用隐藏窗口与独立观察者。名称限制1至9字符，避免路径越界及玩家名过长。

```bash
MC_SERVER_ADDRESS=127.0.0.1:25565 \
06-camera-runtime/start.sh --context train-a
MC_SERVER_ADDRESS=127.0.0.1:25566 \
06-camera-runtime/start.sh --context train-b
PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python \
06-camera-runtime/src/test/live_multiworld_rgb.py
06-camera-runtime/start.sh --context train-a --stop
06-camera-runtime/start.sh --context train-b --stop
```

EN: MC119 verified two full native worlds, 100 RGB frames each from tick10 to1000, unique frame identities, matching snapshots, vanilla/training pack separation, and UAT camera changes during sampling. Images are 256×256 RGB. Initial texture loading exceeded the frame deadline and correctly discarded that transition; the acceptance fixture now waits for completed resource loading. This functional test does not establish sustained capacity.

繁體：MC119兩世界各100張RGB、tick10至1000，影格身份唯一且快照相符；原版／訓練貼圖及UAT切換保持隔離。首次貼圖載入超時正確丟棄轉移，夾具改為等待完成。此功能測試不代表長時間容量。

简体：MC119两世界各100张RGB、tick10至1000，影格身份唯一且快照相符；原版／训练贴图与UAT切换隔离。首次加载超时正确丢弃转移，夹具改为等待完成。此功能测试不代表持续容量。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/multiworld-rgb-result.json`, `multiworld-rgb-{a,b}.jsonl`, `multiworld-{a,b}.png`, `multiworld-native.png`; earlier cases / 先前案例 / 先前案例: `mc119-loading-before/`, `mc119-outward-view/`.
