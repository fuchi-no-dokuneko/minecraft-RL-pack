# Action bindings / 動作綁定 / 动作绑定

EN: Generated ActionFrame now represents horizontal movement, jump/sprint/sneak, yaw/pitch and one operation. The old Vec3 fields could not carry these inputs. WebUI world identities and requests consume generated TypeScript types with the same snake_case names as the platform. Router command_seq remains server-owned.

繁體：產生的ActionFrame已包含水平移動、跳躍／衝刺／潛行、朝向及單一操作；舊Vec3無法表達這些輸入。WebUI身份與請求使用產生的TypeScript型別及平台一致的欄位名稱；command_seq由Router持有。

简体：生成的ActionFrame已包含水平移动、跳跃／冲刺／潜行、朝向及单一操作；旧Vec3无法表达这些输入。WebUI身份和请求使用生成的TypeScript类型及平台一致的字段名称；command_seq由Router持有。

EN: Native test: TypeScript encodes a Step, Java parses/re-encodes it, Python decodes and submits it through the real platform/WorldLink. Two frames preserve true/false flags, zero orientation, operation presence and request identity. The human jumps to y65.0244, moves east, drops exactly one soul, then receives sneak and yaw0. Game-thread events match both requests at ticks1/11; completed ticks are10/20.

繁體：實測由TypeScript編碼、Java解碼再編碼、Python讀取後經平台及WorldLink操作遊戲。兩組動作保留真假旗標、零朝向、操作有無及身份。人類跳至y65.0244、向東移動、拋出一粒靈魂石，再接收潛行及yaw0；事件tick1／11、完成tick10／20。

简体：实测由TypeScript编码、Java解码再编码、Python读取后经平台和WorldLink操作游戏。两组动作保留真假旗标、零朝向、操作有无及身份。人类跳至y65.0244、向东移动、抛出一粒灵魂石，再接收潜行和yaw0；事件tick1／11、完成tick10／20。

EN: A headful browser also sent an actual regional query to world B; generated request identity equaled the native response. Java and WebUI builds and70 SDK/platform checks passed. WorldPacket's existing body_json transport remains unchanged.

繁體：有視窗瀏覽器向B查詢真實區域，產生型別的請求身份與原生回覆相等。Java、WebUI建置及70項檢查通過；既有WorldPacket傳輸不變。

简体：有窗口浏览器向B查询真实区域，生成类型的请求身份与原生回复相等。Java、WebUI构建及70项检查通过；已有WorldPacket传输不变。

EN / 繁 / 简: Reproduce / 重現 / 复现: generate SDK Python/TS; build module02 and07; run module03 `src/test/live_binding_actions.py b`, then module07 `src/test/binding_identity_gui.mjs` through `run_gui.py`. Evidence / 證據 / 证据: `fan-out/binding-actions/`, `binding-identity-result.json`, `binding-identity-web.png`, `mc125-*.log`.
