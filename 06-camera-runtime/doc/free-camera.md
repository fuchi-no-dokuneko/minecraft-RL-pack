# Free camera / 自由鏡頭 / 自由镜头

EN: Close native screens, then press F8 to enter or leave free view. WASD moves relative to the view, mouse turns, Space rises, Shift descends and Ctrl speeds up. F7 does not step the world in free view. Returning restores the previous camera configuration; F6 actor selection exits free view.

繁體：關閉原生選單後按F8進出自由鏡頭；WASD依視角移動、滑鼠轉向、Space升、Shift降、Ctrl加速。自由鏡頭的F7不推進世界；返回恢復原鏡頭設定，F6選擇角色亦會退出自由鏡頭。

简体：关闭原生菜单后按F8进出自由镜头；WASD依视角移动、鼠标转向、Space升、Shift降、Ctrl加速。自由镜头的F7不推进世界；返回恢复原镜头，F6选择角色亦会退出自由镜头。

EN: Inputs use SetCamera for camera_id=uat, separately from ActorAction. Free view works with an actor lease or as an observer. Entering from PLAY sends neutral actor input once. Training camera configuration is preserved. Default start/status/stop now use the same uat process record; explicit --context train remains separate.

繁體：輸入經SetCamera只修改uat，與ActorAction分開；持角色租約或純觀察皆可使用。PLAY進入時提交一次neutral。訓練鏡頭設定保留；預設啟停查詢共用uat程序紀錄，明示train仍獨立。

简体：输入经SetCamera只修改uat，与ActorAction分开；持角色租约或纯观察皆可使用。PLAY进入时提交一次neutral。训练镜头设置保留；默认启停查询共用uat进程记录，显式train仍独立。

```bash
06-camera-runtime/start.sh
06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_free_camera.py
06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_free_camera.py --observe-only
```

EN: MC065 native GUI cases both PASS. Movement, elevation, mouse look, F7 isolation and return were executed; tick0, actors, souls, damage, storage and events stay equal. Server/rendered poses match within0.0001. Evidence: fan-out/free-{camera,observer}-{result,api,views,states}.json and run logs. Screenshots are in the Minecraft milestone directory. Training RGB pixels, PLAY entry and arbitrary camera routes are not newly qualified by these cases.

繁體：MC065兩個原生GUI案例PASS；實測移動升降轉向、F7隔離及返回，tick0、角色、資源傷害儲物與事件相等；服務端與渲染姿態差小於0.0001。證據見fan-out與里程碑；未由此新增驗收訓練RGB、PLAY進入及任意鏡頭路線。

简体：MC065两个原生GUI案例PASS；移动升降转向、F7隔离及返回已测，tick0、角色、资源伤害储物与事件相等，姿态误差小于0.0001。证据见fan-out与里程碑；训练RGB、PLAY进入及任意镜头路线另验。
