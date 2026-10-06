# Locked rebuild / 鎖檔重建 / 锁档重建

EN: `fresh_build.py` copies closing Gradle and uv locks before building in a
new directory. Python uses `uv sync --frozen`; Gradle verifies downloaded
dependencies strictly. Caches and the installed JDK are shared, source,
outputs and Python environments are independent. `MC_FRESH_EVIDENCE` selects
an evidence directory; `fresh_live.py` then runs exact steps and twenty routes.

繁體：先複製結案鎖檔再於新目錄建置。Python使用frozen同步，Gradle嚴格
驗證下載依賴；共用快取及JDK，原始碼、建置產物與Python環境各自獨立。
指定MC_FRESH_EVIDENCE保存證據，再執行原生步進與二十次路線測試。

简体：先复制锁文件再重建；共用缓存及JDK，源码、产物及Python环境独立。
frozen同步及严格依赖验证后，再执行原生步进与二十次路线测试。

EN: The first strict rebuild found 51 Loom-generated JARs with changed ZIP
bytes but identical entry contents. `closure_loom.py REFERENCE_BUILD` records
content hashes and scopes the Gradle trust exception to the exact local
remapping groups. `fresh_locks.py` requires all generated contents to match;
upstream artifacts keep their original SHA256 checks. This uses Gradle's
[scoped artifact trust](https://docs.gradle.org/8.12/userguide/dependency_verification.html).
The failed attempt and comparison stay in the evidence directory.

繁體：首次嚴格重建發現51個Loom產生的JAR封裝位元不同，內部檔案相同。
只對確切本機轉換群組調整Gradle驗證，另以鎖定內容雜湊逐項比對；
上游下載檔仍須通過SHA256。失敗紀錄與差異比較保留。

简体：51个本机生成JAR仅封装不同；精确限定转换群组，另外强制比对
内部内容哈希。上游SHA256验证保留，失败及比较记录也保留。

EN: `closure_minecraft.py` verifies downloaded client/server distributions and
all indexed asset objects against Mojang's manifest, then records SHA256 hashes.
繁體：原生遊戲分發檔與全部索引資產先核對Mojang清單，再保存SHA256。
简体：原生游戏分发文件及全部索引资产核对Mojang清单后，保存SHA256。
