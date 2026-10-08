# Protocol identity / 協定身份 / 协议身份

EN: WorldLink registration includes `contract.version` and `schema_sha256`.
The hash covers shared Protobuf, capability and settings schemas. Platform
rejects missing or unequal identities with gRPC FAILED_PRECONDITION /
PROTOCOL_MISMATCH before world registration and READY. Matching identity is a
compatibility gate, not proof that every capability implementation is correct.

繁體：WorldLink 登記攜帶版本及合約雜湊，涵蓋 Protobuf、能力與設定。
缺失或不符時，在登記及 READY 前拒絕；合約相符不代表全部功能已驗收。

简体：WorldLink 注册携带版本及合约哈希，涵盖 Protobuf、能力与配置。
缺失或不符时，在注册及 READY 前拒绝；合约相符不代表所有功能已验收。

EN: `protocol_manifest.py` regenerates the checked-in SDK resource; `--check`
verifies it. SDK installation and runtime Gradle builds check consistency.
Python wheels include the manifest; Gradle embeds the same file in the JAR.
Regenerate after schema edits. Increment its generator's semantic version for
incompatible behavior changes not expressed by schemas. Upgrade Driver and
platform together; older Drivers without this identity are rejected.

繁體：修改 schema 後執行產生器；未由 schema 表達的不相容語義改動，
須提升產生器版本。Python 套件及 JAR 攜帶同一資訊；Driver 與平台同步升級。

简体：修改 schema 后执行生成器；未由 schema 表达的不兼容语义变更，
须提升生成器版本。Python 包与 JAR 携带相同信息；Driver 与平台同步升级。
