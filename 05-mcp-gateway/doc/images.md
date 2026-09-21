# MCP images / MCP圖片 / MCP图片

EN: `observe_image` returns two MCP content blocks: JSON facts and an actual
`image/png` image. The native RenderWorker captures 256×256 RGB through the shared
FrameFence. World, incarnation, episode, tick, snapshot and camera identities
remain in the JSON. Observation does not advance the simulation.

繁體：`observe_image`回傳JSON事實與真正的`image/png`圖片兩個MCP內容區塊。
原生RenderWorker經共用FrameFence擷取256×256 RGB，JSON保留世界、程序世代、
回合、tick、快照及鏡頭身份。觀測不推進模擬。

简体：`observe_image`返回JSON事实与真正的`image/png`图片两个MCP内容块。
原生RenderWorker经共用FrameFence采集256×256 RGB，JSON保留世界、进程世代、
回合、tick、快照及镜头身份。观测不推进模拟。

EN: Connect to `https://127.0.0.1:8444/mcp` using the project's self-signed TLS.
Select the camera with `camera_configure`, then call `observe_image` with
`world_uuid`, `incarnation`, `episode_id`, `request_id` and `camera_id` (default
`uat`). Use `step_world` to act, then observe the frozen completion tick.
The receiving AI client must support MCP image content to see pixels.

繁體：使用專案自簽TLS連線，先以`camera_configure`設定鏡頭，再呼叫圖片工具。
輸入上述世界、回合、請求與鏡頭欄位；`step_world`動作後可觀測凍結的完成tick。
接收端AI客戶端須支援MCP圖片內容，才能觀看像素。

简体：使用项目自签TLS连接，先配置镜头，再调用图片工具。
输入上述世界、回合、请求与镜头字段；动作后观察冻结的完成tick。
接收端AI客户端须支持MCP图片内容。

EN: Native HTTPS tests passed for witchR, humanR and humanS, including a later
tick. Stale episodes and renderer timeout return errors without image content.
Four PNGs independently decoded as RGB256×256 and portraits were inspected.
No Torch, Pillow dependency, desktop capture or additional GUI was added.

繁體：原生HTTPS測試通過三種角色及後續tick；舊回合與渲染逾時只回錯誤。
四張PNG已獨立解碼，角色圖片已檢視。未增加Torch、Pillow或額外GUI。

简体：原生HTTPS测试通过三种角色及后续tick；旧回合与渲染超时只回错误。
四张PNG已独立解码，角色图片已检查，未增加额外GUI或模型依赖。

EN / 繁 / 简: Reproduce / 重現 / 重现:
`05-mcp-gateway/.local-tool-app/venv/bin/python 05-mcp-gateway/src/test/live_image_tool.py`
Evidence / 證據 / 证据: `fan-out/mcp-image-result.json`,
`fan-out/mcp-image-decoding.json`, `fan-out/mcp-image-*.png`.
