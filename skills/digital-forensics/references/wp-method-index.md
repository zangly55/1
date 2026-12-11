# 取证方法索引：知识点、经验与比赛 WP

只按当前题意打开相关来源页。验证状态逐项标明，参考WP与本地检材复验分开；即使历史条目已复验，也不得直接继承为新检材答案。详细来源、题号及范围见各归档页。

| 检索词 / 触发问题 | 知识库条目 | 本轮状态 |
| --- | --- | --- |
| Android 随机 MAC、服务器旧配置、历史监听端口 | [2026 西电长安杯](https://github.com/zangly55/1/blob/main/knowledge/cases/2026-changan-xidian-wp-methods.md) | 官方题解报告，未复验 |
| Poe 消息分类、微信视频号关注、缓存与实际操作 | [2025 美亚杯个人赛](https://github.com/zangly55/1/blob/main/knowledge/cases/2025-meiya-individual-xd-wp-methods.md) | 原作者报告，未复验 |
| 微信加好友时间、鸿蒙新闻缓存、阅读计数 | [2026 平航杯](https://github.com/zangly55/1/blob/main/knowledge/cases/2026-pinghang-xd-wp-methods.md) | 原作者报告，含争议 |
| Volatility 3、Linux/macOS banner、Windows PDB、符号匹配失败 | [内存符号匹配](https://github.com/zangly55/1/blob/main/knowledge/topics/volatility3-symbol-matching.md) | 官方文档核对，未检材复验 |
| SQLite WAL、salt、累计校验和、提交帧、历史版本计数 | [WAL 提交边界](https://github.com/zangly55/1/blob/main/knowledge/topics/sqlite-wal-commit-validation.md) | 官方文档＋合成样例局部验证 |
| Wireshark、TCP 重传/乱序、lost_segment、业务提交计数 | [TCP 分析标记边界](https://github.com/zangly55/1/blob/main/knowledge/topics/wireshark-tcp-analysis-boundaries.md) | 官方文档交叉核对，未抓包复验 |
| NTFS USN、变长记录、Reason 位掩码、改名关联、日志实例 | [USN 记录与实例边界](https://github.com/zangly55/1/blob/main/knowledge/topics/ntfs-usn-record-boundaries.md) | 官方文档＋手工字节样例局部验证 |
| systemd journal、接收/源时间、单调时间、boot ID、JSON null/数组 | [journal 时间与导出边界](https://github.com/zangly55/1/blob/main/knowledge/topics/systemd-journal-time-export-boundaries.md) | v255 官方文档核对，未日志复验 |
| Android FBE、CE/DE、Direct Boot、锁屏、用户/工作资料、数据缺失 | [CE/DE 证据范围](https://github.com/zangly55/1/blob/main/knowledge/topics/android-fbe-ce-de-evidence-scope.md) | 官方文档核对，未设备复验 |
| EXE/DLL、PE、RVA/VA/文件偏移、证书表、REPRO、构建时间戳 | [PE 地址与时间戳边界](https://github.com/zangly55/1/blob/main/knowledge/topics/pe-address-timestamp-boundaries.md) | 官方文档交叉核对，未样本复验 |
| 多阶段flag、入口口令与输出混淆、相邻题指定输入、纠错回放 | [数证Q101纠错与做题复盘](https://github.com/zangly55/1/blob/main/knowledge/cases/20261121093215T-shuzheng-preparation.md)；[本地核验步骤](program-answer-validation.md) | 原PE字节与写出链已复核，旧答案撤回；无官方判题 |
| 删除MFT、驻留正文、LogFile Undo、覆盖流哈希 | [数证Q63/Q73恢复边界](https://github.com/zangly55/1/blob/main/knowledge/cases/20261121093215T-shuzheng-preparation.md)；[本地字段语义](offline-evidence-semantics.md) | 部分原件复验；覆盖目标仍未确认，不继承候选 |
| 豆包IndexedDB、UTF-16、备份口令、GCM认证、主应用/分身、跨检材依赖 | [数证华为补证](https://github.com/zangly55/1/blob/main/knowledge/cases/20261121093215T-shuzheng-preparation.md)；[本地来源与认证](encrypted-artifact-validation.md) | 来源及两个必要模块已认证；不泛化迭代参数或全部模块 |
| 无人机、DJI TXT/DAT、FlightRecord、文件头与解密帧、HomePoint、航迹和高度 | [无人机日志取证](https://github.com/zangly55/1/blob/main/knowledge/topics/drone-flight-log-forensics.md) | 2021美亚/2026FIC作者报告＋工具文档核对，未原件复验 |
| 邮件头、Received、EHLO、Authentication-Results、authserv-id、认证 pass、转发附件 | [邮件头信任边界](https://github.com/zangly55/1/blob/main/knowledge/topics/email-header-trust-boundaries.md) | RFC 5321/8601 文档核对，未邮件复验 |
| 物联网 IoT、MQTT、RETAIN/DUP、消息过期、Mosquitto 持久化、网关-App-设备关联 | [MQTT 留存与证据边界](https://github.com/zangly55/1/blob/main/knowledge/topics/iot-mqtt-retained-evidence-boundaries.md) | MQTT 5.0 与官方手册核对，未设备/抓包复验 |
| 可穿戴、Health Connect、StepsRecord、步数重叠、来源优先级、最后修改时间 | [手机与手表步数](https://github.com/zangly55/1/blob/main/knowledge/topics/health-connect-steps-provenance.md) | 官方文档核对，未设备复验 |

目录与后续阅读进度：[学习目录](https://github.com/zangly55/1/blob/main/knowledge/topics/competition-wp-learning.md)。先核对应用版本和数据结构，缓存、配置和运行证据按各自含义解释。
