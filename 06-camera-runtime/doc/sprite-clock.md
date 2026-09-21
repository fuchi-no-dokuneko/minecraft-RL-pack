# Sprite clock / 貼圖時鐘 / 贴图时钟

EN: Native atlas animations now seek to episode tick before applying a camera view or FrameFence. The adapter uses the native frame list, durations, mipmaps and interpolation; repeated frames and variable durations retain their original meaning. Ordinary client animation remains available outside this rendering scope. Resource reload creates fresh native animators.

繁體：套用鏡頭或影格屏障前，原生圖集動畫依回合tick定位；使用原生影格清單、時長、mipmap與插值，保留重複影格及不同時長。此渲染範圍外仍使用普通客戶端動畫；資源重載建立新動畫器。

简体：镜头及影格屏障将原生图集动画定位至回合tick，保留原生时长、重复影格、mipmap及插值。范围外使用普通客户端动画，资源重载重建动画器。

EN: Fixed/free observations discard an inherited actor target. Their explicit pose remains usable after the previous tracked actor disappears during Reset. Actor-following modes still validate their target. This avoids ACTOR_UNKNOWN from an irrelevant previous target.

繁體：固定及自由觀測清除沿用的角色目標，因此原追蹤角色於Reset消失後，指定座標仍可取圖；跟隨模式仍驗證角色。修正無關舊目標造成的ACTOR_UNKNOWN。

简体：固定及自由观测清除旧角色目标，Reset后指定坐标仍可取图；跟随模式继续验证角色。

EN: Reproduce native water checks on world B with module 06 Python, PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test and src/test/live_water_rgb.py. Same seed/tick/pose previously differed by 22,307 pixels after Reset. The corrected run has zero frozen and Reset differences; advancing tick40→47 changes 28,772 pixels. Both stale-target fixed/free requests pass. Original captures remain under root fan-out/water-animation-before/ and water-stale-target-before/; corrected evidence is water-rgb-result.json and water-rgb-*.png.

繁體：上述測試在B世界重現。修正前同種子、tick及座標重置差22307像素；修正後凍結與重置差0，40至47tick改變28772像素，兩種鏡頭通過舊目標案例。原始及修正證據路徑如上。

简体：B世界修正前重置差22307像素，修正后冻结与重置差0，步进改变28772像素；两种镜头旧目标案例通过。保留原始及修正证据。

EN: Scope is atlas animation. Weather, particles and complete observer isolation have separate acceptance cases.

繁體：此項涵蓋圖集動畫；天氣、粒子及完整觀察端隔離使用分開驗收。

简体：此项覆盖图集动画；天气、粒子及完整观察隔离分别验收。
