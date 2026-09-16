# Locked build / 鎖定建置 / 锁定构建

The first fresh checkout failed Gradle verification for 52 locally remapped
Fabric/WorldEdit JARs. Comparing every ZIP entry showed identical names and
content bytes; ZIP timestamps differed. The failure and full comparison remain
in `evidence/closure/remapped-artifact-differences.json.gz` and the first build logs.

首次新目錄建置因 52 個本機重映射 JAR 的 ZIP 時間戳不同而失敗。
逐一比較全部檔案名稱與內容均相同；原失敗日誌與差異證據完整保留。
首次新目录构建因 52 个本机重映射 JAR 的 ZIP 时间戳不同而失败。
逐一比较全部文件名与内容均相同；原失败日志与差异证据完整保留。

Gradle still verifies downloaded artifacts against recorded SHA-256 values.
Its exact 52 local output coordinates use scoped trusted-artifact entries.
Before Java compilation, mandatory `verifyLoomOutputs` checks every remapped
JAR against `mod/gradle/loom-content-lock.json.gz`: the complete entry set and
all entry bytes are hashed, excluding ZIP timestamps and entry ordering.
The final mod JAR must still match its complete SHA-256 in `versions.lock.json`.

下載原件仍由 Gradle 驗證 SHA-256。僅 52 個指定本機產物改由必要的
`verifyLoomOutputs` 檢查全部項目與內容，排除 ZIP 時間戳及封裝順序。
最終模組 JAR 仍須符合結案鎖檔的完整 SHA-256。
下载原件仍由 Gradle 验证 SHA-256。仅 52 个指定本机产物改由必要的
`verifyLoomOutputs` 检查全部条目与内容，排除 ZIP 时间戳及封装顺序。
最终模组 JAR 仍须符合结案锁文件的完整 SHA-256。

The fresh experiment reuses verified tool/download caches on this Ubuntu
installation; it creates new source, build, Python environment and world
directories. It does not demonstrate installation on an empty operating system.
實驗重用已驗證工具與下載快取，原始碼、建置、Python 環境與世界均為新目錄。
此實驗不代表已驗證全新作業系統安裝。
实验复用已验证工具与下载缓存，源码、构建、Python 环境与世界均为新目录。
此实验不代表已经验证全新操作系统安装。

Reference / 參考 / 参考:
[Gradle dependency verification](https://docs.gradle.org/8.12/userguide/dependency_verification.html).
