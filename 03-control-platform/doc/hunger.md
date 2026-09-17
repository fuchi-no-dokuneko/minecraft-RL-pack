# Hunger toggles / 飢餓開關 / 饥饿开关

EN: Native B completed 500 enabled ticks, 1,000 disabled ticks and 1,000
re-enabled ticks. Human R sprinted/jumped along a reversing route; Human S
patrolled. Both changed position. Every disabled sample had food 20,
exhaustion 0 and health 20. Switching applied at the returned boundary tick.
Reset restored tick zero, enabled hunger, food 20 and exhaustion zero.

繁體：原生B完成啟用500、停用1000、重啟1000tick。人類R沿往返路線衝刺跳躍，
人類S巡邏，兩者位置皆有變化。停用樣本的食物均為20、疲勞0、生命20。
切換於回覆tick生效；Reset恢復tick0、啟用、食物20及疲勞0。

简体：原生B完成启用500、停用1000、重启1000tick。人类R沿往返路线冲刺跳跃，
人类S巡逻，两者位置均有变化。停用样本的食物均为20、疲劳0、生命20。
切换于返回tick生效；Reset恢复tick0、启用、食物20及疲劳0。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_hunger_toggle.py
```

EN: Evidence: `fan-out/hunger-toggle-result.json`, `hunger-toggle-trace.json`
and `hunger-toggle-run.log`. This API test samples every ten ticks. The
separate [native reference](../../02-minecraft-runtime/doc/hunger-reference.md)
compares enabled food handling every tick. Initial saturation can absorb
expenditure before food decreases; the first incorrect food-only assertion
is retained in `fan-out/hunger-initial-saturation/`.

繁體：證據為結果、請求軌跡及執行日誌，接口每十tick取樣；另有逐tick原版
食物處理對照。飽食度會先吸收消耗；最初誤以食物必須下降的失敗斷言另存保留。

简体：证据为结果、请求轨迹及执行日志，接口每十tick采样；另有逐tick原版
食物处理对照。饱食度会先吸收消耗；最初误以食物必须下降的失败断言另存保留。
