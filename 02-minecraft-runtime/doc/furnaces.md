# Furnaces / 熔爐 / 熔炉

EN: Native recipe filling, fuel, frozen progress and output passed on world B.
Recipe availability follows the Actor's vanilla unlocks and active container.
The server exposes native burn/cook ticks and progress in `player_screen.furnace`.
The Minecraft inventory screen uses vanilla furnace textures and progress sprites.

繁體：B世界的原生配方填入、燃料、凍結進度及產出通過。配方依Actor原版解鎖
及當前容器篩選；`player_screen.furnace`提供原生燃燒與烹煮tick及進度。
Minecraft背包畫面使用原版熔爐貼圖與進度圖示。

简体：B世界的原生配方填入、燃料、冻结进度及产出通过。配方依Actor原版解锁
及当前容器筛选；`player_screen.furnace`提供原生燃烧与烹煮tick及进度。
Minecraft背包画面使用原版熔炉贴图与进度图示。

| Native case / 原生案例 / 原生案例 | Ticks/item / 每件tick | Result / 結果 / 结果 |
|---|---|---|
| Furnace / 熔爐 / 熔炉 | 200 | 2 raw iron → 2 iron ingots |
| Blast furnace / 高爐 / 高炉 | 100 | 2 raw iron → 2 iron ingots |
| Smoker / 煙燻爐 / 烟熏炉 | 100 | 2 beef → 2 cooked beef |

EN: Each case uses one coal, checks the tick before completion, retries one fill
three times and rejects a crafting recipe without advancing. Native GUI UAT
opens the furnace, filters recipes, fills two inputs, adds coal and retrieves
one ingot; half-progress and output screenshots were inspected. GUI tests cover
the furnace; smoker/blast checks use the same API and native handlers.

繁體：各例用一煤，核對完成前一tick、三次重送及錯類配方零步進拒絕。
原生鍵鼠開啟熔爐、篩選配方、填兩份材料、加煤及取鐵錠；半程與產出截圖已檢視。
GUI測熔爐，高爐及煙燻爐以共用API與原生處理器驗證。

简体：各例用一煤，核对完成前一tick、三次重送及错类配方零步进拒绝。
原生键鼠打开熔炉、筛选配方、填两份材料、加煤及取铁锭；截图已检查。
GUI测熔炉，高炉及烟熏炉以共用API与原生处理器验证。

EN / 繁 / 简: Run / 執行 / 执行 from repository root:

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_furnaces.py
```

Evidence / 證據 / 证据: `fan-out/furnaces-result.json`, `furnaces-trace.json`,
`native-furnace-result.json`, `native-furnace-states.json` and `mc087-validation.json`.
GUI: `06-camera-runtime/src/test/native_furnace_fixture.py`, then
`live_native_furnace.py`, using the camera venv with
`PYTHONPATH=03-control-platform/src/test`.
