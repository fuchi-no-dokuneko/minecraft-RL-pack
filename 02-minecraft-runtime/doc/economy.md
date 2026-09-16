# Soul transactions / 靈魂石交易 / 灵魂石交易

EN: In the gameplay fixture, the emerald block at (-5,64,-10) creates one human for a fixed cost. The lapis block at (5,64,-10) selects the highest affordable threshold bucket for the submitted amount. Both occupy one block and use shared server-side services through ActorAction. Native manual interaction remains pending.

繁體：玩法夾具的綠寶石方塊 (-5,64,-10) 按固定成本建立一名人類；青金石方塊 (5,64,-10) 依投入量選最高適用門檻。兩者各佔一格，經 ActorAction 使用共用伺服器服務；原生手動互動仍待接入。

简体：玩法夹具的绿宝石方块 (-5,64,-10) 按固定成本创建一名人类；青金石方块 (5,64,-10) 依投入量选择最高适用门槛。两者各占一格，经 ActorAction 使用共享服务；原生手动交互仍待接入。

```json
{"action_type":"reproduce","args":{"block_pos":[-5,64,-10]}}
{"action_type":"purchase","args":{"block_pos":[5,64,-10],"soul_amount":25}}
```

EN: Preflight checks control, resources, range, line of sight, legal birth space and inventory capacity. A batch reserves distinct birth positions. Sampling counters advance only after the entire batch validates. Committed transactions carry resource/item/actor changes and a request-linked transaction ID. Inventories retain vanilla data components. Persistence, shared storage and complete item operations remain unfinished.

繁體：預檢涵蓋控制權、資源、距離、視線、出生空間與背包容量；同批出生保留不同位置，整批驗證後才推進抽樣序列。成功交易附資源、物品、角色變化及請求關聯 ID。背包保留原版資料元件；持久化、共享儲物及完整物品操作尚未完成。

简体：预检涵盖控制权、资源、距离、视线、出生空间与背包容量；同批出生保留不同位置，整批验证后才推进抽样序列。成功交易附资源、物品、角色变化及请求关联 ID。背包保留原版数据组件；持久化、共享储物及完整物品操作尚未完成。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_birth.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_purchase.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_economy_atomic.py
```
