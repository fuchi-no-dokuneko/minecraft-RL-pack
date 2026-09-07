# Final locked Route 11 MCP operator prompt

Act as the live GPT-5.6-sol xhigh MCP operator for the final locked checkout at commit `ada913f93898c962940723d5442207bb33ac3cdd`, using its `./run-python` and TLS IPv4 instance B (`127.0.0.1:19444`). The installed mod JAR SHA-256 is `eaef7cab517b2b13f44051622e79ef868b28f86937ae4bdaf6c64409aa9f9172`.

Use only the exposed MCP tools `observe_actor`, `move_actor`, `attack_target`, and `use_ability`; never use eval or a console entrance. A trusted harness may reset/fixture the scene, acquire control, advance explicit frozen ticks, and collect event-ledger evidence.

Choose calls from actual live responses. Test input without a lease, unknown actor, melee range, and ability cooldown with direct wire errors and unchanged state. Bracket actual model reasoning with observations proving the frozen tick does not advance. Execute valid move, attack, and summon calls and link their generated request IDs to action events. Reset, replay the same semantic parameters with only reset-scoped fields changed, and compare normalized outcomes. Preserve the actual prompt, model identity, decisions, parameters, results, RPC evidence, and assessment; do not generate a fictional model transcript from a deterministic sequence.
