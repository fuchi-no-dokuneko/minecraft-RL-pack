# Native UAT / 原生驗收 / 原生验收

EN: `src/test/demo_*.py` records real world actions through the shared service
and the native UAT framebuffer. Native keyboard/mouse cases use module06's
existing GUI probes. Keep their results separate: API behavior is not proof
that a GUI interaction worked. Demo assertions preserve their own game events.

繁體：`demo_*.py`以共用服務操作真實世界並錄製原生畫面；鍵鼠操作沿用06的
GUI案例。接口結果與鍵鼠結果分開保存，示範另外保留遊戲事件及斷言。

简体：`demo_*.py`记录真实世界动作与原生画面；键鼠沿用06的GUI案例。
接口成功不代表键鼠通过，示范单独保存事件及断言。

EN: Use a fixed elevated view above fixture entities with an empty foreground;
the loaded-policy scene uses first person with only the controlled witch.
The right side is reserved for debug facts. Review screenshots before selecting
a clip. A recording receipt alone does not prove readable framing.

繁體：固定高位鏡頭高於場景實體，前景保持空；策略場景只有受控女巫並用
第一人稱。右側保留除錯欄；選片前人工檢視，錄影回條不等於構圖合格。

简体：高位镜头避开场景实体，策略场景用单角色第一人称。右侧保留调试栏；
选片前人工检查，录影回执不代表画面清楚。

EN: `video_edit.py selection.json` accepts clip, title, duration, optional
start_frame/end_frame and caption intervals. Sources stay unmodified. The edit
manifest records timing changes, retained frames, episodes and capture drops.
`video_finish.py` decodes the complete 60–300 second film and extracts three
review images per chapter. Visual approval remains pending until inspected.

繁體：剪輯清單指定片段、標題、長度及可選幀範圍；保留原片與身份旁錄。
清單記錄變速、回合與丟幀。結片工具完整解碼60至300秒影片，每章抽三張檢視圖；
未人工檢視不能宣稱視覺通過。

简体：剪辑保留原片、身份旁录及变速记录；完整解码60至300秒影片，每章抽三图。
人工检查前，视觉结果保持待定。上传仅限用户授权的最终MP4。
