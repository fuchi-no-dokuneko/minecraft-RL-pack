# Failures / 失敗紀錄 / 失败记录

Current functional gap: route 15 retains full-player parity FAIL; reproduce
and next experiments are in [15](15.md). No unresolved system-permission blocker
was found. All installation/build/test work used the project account.
目前功能缺口為第 15 項原版能力差距；沒有尚未解決的系統權限阻礙。
目前功能缺口为第 15 项原版能力差距；没有尚未解决的系统权限障碍。

Resolved attempts / 已解決嘗試 / 已解决尝试:

- Fresh strict Gradle build: 52 local Loom ZIP timestamps differed, but every entry matched. Exact derived-content locks now run before compilation; downloaded artifacts retain SHA verification. [Details](../mod/doc/reproducibility.md).
- Fresh npm offline install: missing cached tarballs. Exact package-lock archives were downloaded through IPv4, SRI-verified and cached; final offline rebuild passed.
- Fresh observer: absent options.txt showed the native accessibility welcome screen. Launch a new observer directory to reproduce; click Continue, then wait for login. [Screen](../evidence/final/closure/first-launch-welcome.png), [initial failure](../evidence/final/closure/native-suite-first-attempt.json), [retest](../evidence/final/closure/native-suite.json).
- Redstone reference retained old pending updates; clearing the same test region before circuit setup produced six equal final comparisons.
- Concurrent Gradle rebuild removed classes used by runClient; the project build/client lock now rejects overlapping commands.

新目錄的 Loom 封裝時間戳、npm 快取與客戶端歡迎畫面問題均保留失敗及成功證據。
紅石初始佇列與建置並行問題已修正。新目录的 Loom 封装时间戳、npm 缓存与客户端
欢迎界面问题均保留失败及成功证据；红石初始队列与构建并行问题已修复。

The workstation reboot left 21 empty evidence files and two incomplete gzip
streams. These are retained as interrupted attempts and excluded from accepted
proofs; final evidence is independently validated. [Recovery audit](../evidence/recovery/audit-1788807977368098253.json.gz).
重啟留下 23 個損壞證據檔，保留但不計入通過證據。
重启留下 23 个损坏证据文件，保留但不计入通过证据。

Git push cannot complete because no remote destination is configured;
local commits remain available. No OS networking change or network retry was used.
Git 沒有遠端目的地，本機提交保留。Git 没有远程目标，本地提交保留。
