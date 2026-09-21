# RGB results / RGB結果 / RGB结果

EN: Requirements 40.1–40.3 PASS on native world B, with separate UAT/train clients. The final 1,000-frame moving-block run exits 0; maximum projection error is 1.052485 pixels. Every frame has the matching world tick/snapshot and 256×256 uint8 RGB payload. Water frozen/Reset images match exactly; see sprite-clock.md.

繁體：B世界與獨立UAT／train客戶端通過40.1–40.3。最後1000張移動標靶驗證退出0，最大投影誤差1.052485像素；影格與tick、快照及256×256 RGB型別相符。水面凍結與重置完全相同，詳貼圖時鐘文件。

简体：B世界与独立客户端通过40.1–40.3；最后1000张退出0，最大误差1.052485像素，身份、tick、快照、尺寸及类型匹配。水面冻结与重置相同。

EN: UAT vanilla/training changes alter 8,451 block, 12,073 witch and 3,030 item pixels. Training camera ID, pose, pack and dimensions remain fixed, including after UAT changes to top-down. Four native RGB transitions produce finite CNN losses/gradients, parameter delta 0.952834, and a reloadable model. Stopping the train renderer advances the submitted Step by ten ticks, returns discard, and leaves replay size 1→1 with no stale observation cached.

繁體：UAT三種物件外觀差異像素如上；訓練鏡頭、位置、資源及尺寸保持設定。四筆原生RGB轉移完成有限loss、梯度與參數更新並重新載入。停止渲染端後Step完成十tick、回傳discard，經驗池1→1且清除舊影格。

简体：UAT外观变化不影响训练配置；四笔RGB完成模型更新与加载。渲染中断保留实际十tick，丢弃转移，经验池不增加。

EN: Root evidence: fan-out/mc097-pixel-exit.json, pixel-target-results.json, water-rgb-result.json, resource-isolation-results.json, rgb-model.json and rgb-collector-timeout.json. Run pixel_target.py 1000 uat b and live_resources.py b with module 06 Python/PYTHONPATH; module 04 Python runs live_rgb_model.py b and live_rgb_timeout.py b. Start both render contexts against B first.

繁體：證據及重現命令如上；兩個渲染端先連線B。使用所屬模組Python與測試PYTHONPATH。

简体：证据及复现命令如上；先将两个渲染端连接B，使用对应Python与测试PYTHONPATH。

EN: Cold reload exceeded five seconds and correctly discarded; warm retry passed. Logs remain. An earlier wrapper returned 143 after 1,000 checks and release RPCs completed; the full repeat records exit 0. Scope: tested observations and a model update.

繁體：冷資源重載超過五秒而正確拒收，暖機重試通過並保留原紀錄。首次千張包裝程序回報143，完整重跑另記錄退出0。此結果不代表RGB容量或策略學習達標。

简体：冷重载正确拒收，暖机通过；首次包装程序异常退出已保留，完整重跑退出0。容量及策略成功另行验收。
