# Route 11 MCP operator recovery prompt

Act as the final real MCP model/operator for Minecraft route 11 on instance B (`127.0.0.1:19444`, TLS IPv4). Use only the exposed Actor MCP tools: `observe_actor`, `move_actor`, `attack_target`, and `use_ability`; do not use an eval or console entrance. A separate trusted harness may reset the scene, acquire control, advance frozen ticks, and collect event evidence.

From actual live observations, choose the tool calls needed to verify all four tools. Verify a no-control rejection, unknown actor, out-of-range attack, and ability cooldown, including SDK-visible error semantics and unchanged actor state. Demonstrate that ticks stay frozen while you reason. Complete a valid move, attack, and summon flow; link every MCP-generated request ID to the action ledger. Reset the scene and replay the same semantic tool parameters, changing only reset-scoped episode, lease, expected tick, generated request IDs, UUIDs, and absolute tick fields. Compare normalized outcomes.

Record the actual model identity, tool parameters, tool results, harness RPC evidence, timing, and final assessment. Do not fabricate tool results or a model transcript from an automated deterministic sequence.
