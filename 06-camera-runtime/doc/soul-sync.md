# Soul visuals / 靈魂石影像 / 灵魂石图像

EN: Camera views and FrameFence now include soul poses. SoulReplica waits
for native XP entities, applies server poses, clears stale bindings and
prevents local drift. XP spawn packets lack UUIDs, so native/server UUIDs
are reported separately. Missing entities prevent frame completion.
Vertical overview and closeups cover an open channel without intervening
actors or roofs. Four RGB frames pass model-centre projection and frozen
soul-pixel checks. An earlier water-region difference remains unresolved;
whole-frame stability is not certified.

繁體：鏡頭與FrameFence新增靈魂石位置；客戶端等待原生XP實體、套用
伺服器位置、清理舊映射並防止漂移。XP封包沒有UUID，兩端身份分別回報；
缺失實體不能交付完成影格。總覽與近照從開放水道垂直俯視，沒有角色或
屋頂遮擋。四張RGB通過模型中心投影及凍結球體像素檢查；先前水面區域
差異原因未確認，整幅影格穩定性仍待驗。

简体：镜头与FrameFence新增灵魂石位置；客户端等待原生XP实体、应用
服务器位置、清理旧映射并防止漂移。XP封包没有UUID，两端身份分别返回；
缺失实体不能交付完成帧。总览与近照从开放水道垂直俯视，没有角色或
屋顶遮挡。四张RGB通过模型中心投影及冻结球体像素检查；先前水面区域
差异原因未确认，整幅帧稳定性仍待验。

| Case / 案例 / 案例 | Actual / 實際 / 实际 |
|---|---|
| Visual fixture / 視覺 / 视觉 | y65.25 above water; tick300 on dry ground |
| Physics/reload / 物理重啟 / 物理重启 | Original y64.3 fixture retained |
| RGB / 圖像 / 图像 | 256×256×3 uint8; four frames |
| Projection / 投影 / 投影 | Native quad centre; error<=1.14 pixels |
| Frozen / 凍結 / 冻结 | Soul masks and pixels equal |
| Earlier water difference / 水面差異 / 水面差异 | 2036 changed pixels; later pairs equal; cause unconfirmed |

EN: Evidence: fan-out/soul-camera-result.json, soul-rgb-result.json.
Preserved attempts: soul-camera-cropped, soul-camera-missing-orb,
soul-rgb-water-colour, soul-rgb-foot-projection, soul-rgb-frozen-difference.
繁體：上述目錄保留裁切、低可見度、投影檢查修正與水面差異證據。
简体：上述目录保留裁切、低可见度、投影检查修正与水面差异证据。

```bash
for test in soul_views soul_rgb; do
  PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python "06-camera-runtime/src/test/live_${test}.py"
done
```
