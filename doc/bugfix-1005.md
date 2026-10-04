# Bug fixes / 缺陷修正 / 缺陷修正

EN: Review scope: fan-in/bug-check-1005.txt, all items except 05.
繁體：本次修正十五點；第05點依指示保留復活無裝備。
简体：本次修正十五点；第05点按要求保留复活无装备。

| Bugs | Verified result | Local evidence under fan-out/ |
|---|---|---|
| 01 | Overflow batch rejected; balances unchanged; valid transfer succeeds | mc185-transactions.json |
| 02 | Historical snapshot equal; missing blocks discards transition, actual_ticks=1 | mc185-transactions.json |
| 03,11 | Clean/unclean restart; old episode ABORTED; limit remains 500 | mc186-restart-result.json |
| 04 | Paused A does not prevent B lease release/reacquisition | mc186-expiry-result.json |
| 06 | Natural witch born 2424; refill 3624; no catch-up | mc185-natural.json |
| 07 | Shifted castle, six layers, chunks, human template, clock, map size | mc185-scene.json |
| 07 | Inline blocks and shifted target terminate at tick 7 | mc187-template.json |
| 08 | Java, HTTPS and MCP use alternate address/ports | mc186-endpoint-result.json |
| 09 | Invalid release mode leaves PLAY intact | mc185-transactions.json |
| 10 | HTTP timeout recovers original Step40; retry remains tick40 | mc186-timeout.json |
| 12,13 | Direct Gym info identity; new actor gets new lease after Reset | mc185-gym-reset.json |
| 14 | World list advances without Observe during PLAY | mc185-play-monitor.json |
| 15 | Canvas positions exclude Nether and out-of-region actors | mc187-map.log |
| 16 | OFF_HAND shield blocks; main-hand sword retained | mc185-scene.json |

EN: 85 Python tests and two RL lease tests pass. Map selection is a
TypeScript unit test; the other rows use native JVM integration.
The endpoint test uses another IPv4 loopback address, not a separate LAN host.
Scene borders are square and overworld-only; unsupported shapes are rejected.
Historical reads use the existing eight-snapshot cache; expired IDs return
SNAPSHOT_EXPIRED. The edited video is not a throughput measurement.

繁體：通過範圍限於以上缺陷；不代表重新驗收全部47項規格。
場景邊界限主世界正方形。異機LAN及容量不屬本次已驗證結果。
简体：通过范围限于以上缺陷；不代表重新验收全部47项规格。
场景边界限主世界正方形。异机LAN及容量不属本次已验证结果。

[Replay / 重現 / 重现](bugfix-1005-replay.md)

[UAT video / 驗收影片 / 验收视频](uat-1005.md)
