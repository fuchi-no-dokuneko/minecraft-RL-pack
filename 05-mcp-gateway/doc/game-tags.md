# Game tool tags / 遊戲工具標籤 / 游戏工具标签

EN: Every MCP tool advertises `game_type` as a shared string enum. The default
classification is also in tool `_meta`; each completed call includes its tag
and tool name in result `_meta`, including native image results. Clients may
supply a different valid tag. Tags describe calls and do not enforce team
privacy, ownership or gameplay permissions. Existing control sessions remain
the authority for game actions. No client changes are required to use defaults.

繁體：每個MCP工具宣告共用`game_type`列舉及預設分類，工具與結果的`_meta`
均附標籤，含原生圖像回傳。客戶端可提供其他有效標籤；標籤僅作分類，
不實施隊伍隱私或新增控制權限制。遊戲操作沿用既有會話；省略標籤使用預設。

简体：每个MCP工具声明共用`game_type`枚举，工具与结果`_meta`包含分类，
包括原生图像。客户端可传入其他有效标签；标签不增加队伍隐私或权限规则。
游戏操作沿用现有会话；省略标签使用默认值。

| Tag / 標籤 / 标签 | Default examples / 預設例 / 默认例 |
|---|---|
| game_control | acquire, release, transfer, reset |
| game_state_public | observe_world, observe_image, metrics |
| game_state_private | observe_actor |
| game_act | step_world, actor and economy actions |
| game_other | list_worlds, capabilities, camera settings |

EN: `observe_actor(world_uuid, actor_uuid)` returns the actor and completed
snapshot identity through shared Observe. The private tag is advisory. The
gateway logs `MCP_GAME_CALL` with tag, tool and supplied world/actor/request IDs.
Native five-tag validation passed on world A; source and evidence:

繁體：`observe_actor`經共用Observe取得單一角色與完成快照身份；private是提示
標籤。`MCP_GAME_CALL`記錄分類、工具及所提供的世界／角色／請求ID。
五分類已於世界A通過原生驗證。

简体：`observe_actor`经共享Observe读取角色和完成快照身份；private仅为提示。
调用日志保存分类、工具及所提供的ID；五分类已在世界A通过原生验证。

```bash
PYTHONPATH=03-control-platform/src/test \
05-mcp-gateway/.local-tool-app/venv/bin/python \
  05-mcp-gateway/src/test/live_game_tags.py
```

EN / 繁 / 简: `fan-out/mcp-game-tags-result.json`.
