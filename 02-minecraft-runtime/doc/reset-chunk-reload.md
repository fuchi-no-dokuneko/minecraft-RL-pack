# Reset chunks / 重置區塊 / 重置区块

EN: G19 exposed a native rebuild defect: the selected Reset baseline had four
forced chunks before shutdown and five after reload/Reset. Required and ready
sets still contained four. The old cleanup traversed only its current in-memory
set, leaving persisted scene tickets outside that set.

繁體：G19發現程序重建後Reset強制區塊由四變五，但必要及就緒集合仍為四。
舊清理只遍歷當前記憶體集合，漏掉集合外的持久化場景票券。

简体：G19发现进程重建后Reset强制区块由四变五，必要及就绪集合仍为四。
旧清理只遍历当前内存集合，漏掉集合外的持久化场景票券。

EN: Readiness now clears persisted forced chunks outside the four baseline
chunks before including current scene/checkpoint requirements. The training
world owns these forced chunks; projectile tickets use a separate ticket type.
The native one-Reset/one-rebuild regression passed after this change.

繁體：Readiness先清除四個基準外的持久化強制區塊，再加入有效場景及回存需求。
訓練世界管理這些強制區塊，炮彈使用獨立票券；一次Reset及一次程序重建回歸通過。

简体：Readiness先清除四个基准外的持久化强制区块，再加入有效场景及回存需求。
训练世界管理这些强制区块，炮弹使用独立票券；一次Reset及一次进程重建回归通过。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_reset_baselines.py --cycles 1 --rebuilds 1
```

EN: Evidence: fan-out/mc132-reset-rebuild-before/reset-baseline-difference.json,
mc133-reset-smoke.log and mc133-reset-smoke-result.json. JVM completed-load and
cache-holder diagnostics remain in raw traces but are excluded from semantic
equality. Required/ready/forced chunk values remain compared. This fixes the
reported ticket leak; full dimensional terrain Reset remains unqualified.

繁體：上述證據保留前後結果。累積載入及快取診斷保留於原始軌跡；必要、就緒、
強制區塊仍須相等。本次修正票券殘留，完整跨維度地形重置仍未驗收。

简体：上述证据保留前后结果。累计加载及缓存诊断保留于原始轨迹；必要、就绪、
强制区块仍须相等。本次修复票券残留，完整跨维度地形重置仍未验收。
