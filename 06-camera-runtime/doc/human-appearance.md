# Human appearance / 人類外觀 / 人类外观

EN: Human R/S select the native default skin and model using actor_uuid. Fresh player entity/profile UUIDs remain separate, so Reset still starts fresh advancement state. The override applies only to registered human actors. Live views carry all human appearance identities, including fixed views without a selected target. Disconnect clears the mapping.

繁體：人類R／S按actor_uuid選擇原生預設皮膚與模型。玩家實體／profile仍使用新UUID，Reset保留成就重設語義；只覆寫已登記人類Actor。固定無目標鏡頭也接收全體人類外觀身份，斷線清除映射。

简体：人类R／S按actor_uuid选取原生默认皮肤和模型；实体/profile仍为新UUID，Reset重置成就。只覆盖已登记人类，固定无目标视角也接收全部人类身份，断线清除映射。

EN: Snapshot entity_age and limb_animation copy native server state. The renderer applies them before drawing; FrameReady and live-view diagnostics report the actual skin, model and age. Selection uses [DefaultSkinHelper](https://maven.fabricmc.net/docs/yarn-1.21.1+build.3/net/minecraft/client/util/DefaultSkinHelper.html). Resource packs still resolve the selected native texture path.

繁體：快照年齡及肢體動畫來自伺服器，渲染前套用；FrameReady及即時鏡頭記錄實際皮膚、模型及年齡。皮膚選擇使用上述原生API，資源包仍解析對應貼圖路徑。

简体：快照年龄及肢体动画来自服务器，绘制前应用；影格及实时视角记录实际皮肤、模型和年龄。资源包继续解析原生贴图路径。

EN: The original three-reset test failed: one human changed 14,919 of 65,536 RGB pixels. After adding age evidence, a second failure exposed entity_age 1→640 while tick and simulation_updates stayed zero. The vanilla player exception incremented age before HumanPlayer.tick. TickGate now freezes human actors and vehicles carrying them before that increment. Other player/observer behavior retains its existing path; mounted parity is not yet qualified.

繁體：原本三次Reset最多改變14919像素；新增年齡證據後發現tick與物理更新皆0，年齡仍1至640。原版玩家例外在角色tick之前增加年齡；已提前攔截人類及其載具。觀察者維持原有流程，騎乘對照未驗收。

简体：原测试最多变化14919像素，年龄证据又发现tick及物理更新均0而年龄1至640。现在提前拦截人类及其载具；观察者沿用现有路径，骑乘对照未验收。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/human-appearance-before.json`, `human-appearance-age-drift/`; run `src/test/live_human_appearance.py --label <run>` using the camera Python and `PYTHONPATH=03-control-platform/src/test`. Runtime quota test: `03-control-platform/src/test/live_human_age.py`.
