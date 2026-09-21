# TNT views / TNT畫面 / TNT画面

EN: Vanilla spawn packets left the frozen cannon projectile above its shooter while the server had advanced two blocks. TntViews sends identity, age, position and fuse to UAT views and RGB fences. TntReplica applies that state, suspends client TNT ticks and removes departed replicas. Missing native entities keep the frame unready.

繁體：原生封包令凍結炮彈停在射手頭上，伺服器已前進兩格。UAT及RGB共用身份、年齡、位置與引信同步；客戶端不自行推進TNT，移除同步清理副本，缺少實體時畫面維持未就緒。

简体：原生封包令冻结炮弹停在射手头上，服务器已前进两格。UAT及RGB共用身份、年龄、位置与引信同步；客户端不自行推进TNT，移除同步清理副本，缺少实体时画面维持未就绪。

EN: The native test uses F6 acquisition, right-click, F7 and Shift+F7. An elevated fixed camera shows three humans and the projectile path. API and native-input fire/hit/damage events are compared after mapping logical roles. RGB checks pose/fuse, frozen subject pixels, next-tick travel, impact removal and in-flight Reset. This does not establish visual parity for every projectile type.

繁體：鍵鼠使用F6接管、右鍵、F7及Shift+F7；斜上固定鏡頭顯示人物及飛行路徑。API與鍵鼠射擊、命中及傷害按角色映射比較。RGB驗證位置、引信、凍結像素、移動、命中及重置；未宣稱所有投射物畫面通過。

简体：键鼠使用F6接管、右键、F7及Shift+F7；斜上固定镜头显示人物及飞行路径。API与键鼠射击、命中及伤害按角色映射比较。RGB验证位置、引信、冻结像素、移动、命中及重置；未宣称所有投射物画面通过。

EN / 繁 / 简: Scripts / 腳本 / 脚本 under `src/test`: `native_weapon_fixture.py`, `live_native_weapon.py`, `live_tnt_rgb.py`. Set `PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test`; run with the camera module's venv from the project root.

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/native-weapon-result.json`, `weapon-program-result.json`, `tnt-rgb-result.json`. Original failure / 原失敗 / 原失败: `fan-out/mc106-tnt-render-before`. Native image paths are recorded in the result; RGB images are `fan-out/tnt-rgb-*.png`.
