# 数字取证知识库

## 2026-12-27 CTF 附件取证的 MCP 选择

[流量包、事件日志与文件类型](topics/digital-forensics-agent-configuration.md#2026-12-27-ctf-附件取证的-mcp-选择)。对照 mcpcap、TingLan 与 EventWhisper 的统计范围，记录 FileSniff 的模拟文件头测试及中文社区资料的核验边界。

## 2026-12-15 Pi 与 Codex 取证流程对照

[同题核验与交接版本](topics/digital-forensics-agent-configuration.md#2026-12-15-pi-gpt-取证团与-codex-对照)记录模拟题 SIM1 的收发事件核对、取样边界、全表复算、交接异议与中断恢复。

## 2026-12-15 Pi 本地取证团

[本地分批与逐题复核](topics/digital-forensics-agent-configuration.md#2026-12-15-pi-本地分批与逐题复核)记录样本可读性、前置题调度、原文行号、独立复核和按版本续办。仅用合成材料验证流程。

## 2026-12-15 西电长安杯题解复核

[题意与取值复核](cases/2026-changan-xidian-wp-methods.md#2026-12-15-题意与取值复核) · [答卷复核中的字段与事件](topics/forensic-wp-review-pitfalls.md#2026-12-15-答卷复核中的字段与事件)。覆盖时间、集合、图文差异和答卷版本，按公开题解整理。

## 2026-12-12 取证技能持续优化

[答卷快照与笔录保真](topics/digital-forensics-agent-configuration.md#2026-12-12-答卷快照与笔录保真) · [采集标识与检索口径](topics/ges-windows-forensics-sop.md#2026-12-12-采集标识与检索口径) · [知迹复核与输出恢复](topics/qzforensics-agent-architecture.md#2026-12-12-知迹复核与输出恢复)。本轮在合成环境复核。下方同日早期记录保留当时的验证范围。

## 2026-12-12 取证技能优化与回归

[技能与签收](topics/digital-forensics-agent-configuration.md#2026-12-12-取证技能优化与回归) · [火眼复用与覆盖](topics/ges-windows-forensics-sop.md#2026-12-12-复用与覆盖条件更新) · [工作台回归](topics/qzforensics-agent-architecture.md#2026-12-12-工作台接入回归)。下方同日审查记录为修正前基线。回归使用合成材料，未复查历史案件。

## 2026-12-12 取证技能与框架审查

[笔录保真与团队复核](topics/digital-forensics-agent-configuration.md#2026-12-12-取证技能与框架审查) · [同路径复用与批量零命中](topics/ges-windows-forensics-sop.md#2026-12-12-同路径复用与批量零命中) · [输出回查与中文路由](topics/qzforensics-agent-architecture.md#2026-12-12-输出回查与中文路由)。记录合成测试和规则差异，保留待验收项，未改动技能。

## 2026-12-12 个人离线取证工作台

[独立工作台与合成验收](topics/qzforensics-agent-architecture.md#2026-12-12-独立工作台与合成验收) · [实时执行会话与方法分派](topics/qzforensics-agent-architecture.md#执行会话与方法分派)。记录只读预览、跨文件时间差、方法出处、分阶段核验和模型引用边界。

[QZForensics 原版试跑](topics/qzforensics-agent-architecture.md#原版试跑) · [个人取证入口与流程复用](topics/qzforensics-agent-architecture.md#个人取证入口与流程复用)。记录合成检材入库、模型故障恢复、技能调用、事实回写、目标验收与综合报告的清单缺口。

## 2026-12-11 Pi 取证工作台与离线工具链

[技能升级与自检](topics/digital-forensics-agent-configuration.md#2026-12-11-离线工具链案件台账与-pi-工作台) · [QZForensics 静态架构](topics/qzforensics-agent-architecture.md)。记录工具预算、台账、复核分工及当前验收范围。

## 2026-12-09 Craft Anything 接入 Codex

[技能归类与 MCP 验收](topics/digital-forensics-agent-configuration.md#2026-12-09-craft-anything-的技能与-mcp)。已验证 Codex 工具调用和合成 WASM 静态解析，记录了按需工具组的列表刷新限制。

## 取证知识点速查

[按题目查文件、表与字段](topics/forensic-artifact-quick-reference.md)。涵盖 iPhone、Android、Windows、Linux、网络与邮件、物联网、程序与内存及资金流水，附核验要点和原案例或专题链接。 Android 部分补充手机检材常见数据及采集覆盖范围。

## 2026-11-23 Kubernetes 与 VMware ESXi 比赛 WP

[数证杯 K8s 与龙信杯 ESXi 服务器章节选读](cases/2025-kubernetes-esxi-xd-wp-reading.md)。前者沿节点追到容器与持久卷，后者沿 VMFS 和 VMDK 进入来宾系统。保留作者报告、题号与复核边界。

## 2026-11-23 Kubernetes 与 VMware ESXi 取证

[证据位置与跨层时间线](topics/kubernetes-esxi-forensics.md)。涵盖 API 审计、容器与节点日志、ESXi 与 vCenter 日志、VMDK 快照链，以及 Pod 掉线的跨层归因。已核对官方文档，示例未用实物检材复验。

## 2026-11-23 取证 skill 自动分派与专家复核

[自动分派与专项专家复核](topics/digital-forensics-agent-configuration.md#2026-11-23-自动分派与专项专家复核)：同一入口按检材委派，执行者按专项指南作业，独立复核者按来源核对步骤与结论。用合成服务器日志和笔录完成分工与冲突检查，未使用真实检材。原部署记录保留在同页。

## 2026-11-23 每日学习：物联网 MQTT

新增 [MQTT 留存、重复消息与持久化边界](topics/iot-mqtt-retained-evidence-boundaries.md)：依据 MQTT 5.0 标准和 Mosquitto 官方手册，区分留存状态、重投报文、业务事件与盘上状态。仅文档核对，未设备/抓包复验。用户新增的物联网轮换范围及本轮进度见[学习目录](topics/competition-wp-learning.md)。

## 2026-11-22 每日学习：邮件头信任边界

新增 [Received 与 Authentication-Results](topics/email-header-trust-boundaries.md)，依据 RFC 5321 与 RFC 8601 的选读章节，区分头字段声明与可核查来源，避免把认证 pass 当作内容可信或操作者证明。仅文档核对，未连接邮箱或复验邮件；范围见[学习目录](topics/competition-wp-learning.md)。

## 2026-11-21 数证无人机案件

[遥控器离线解析与十题复核](cases/20261121135627D-shuzheng-drone-preparation.md)。210 份飞行 TXT 中离线解出 143 个架次，另核对新版文件头、账号同步、弹窗告警、固件与授权配置。二审发现序列化授权中心与明文字段冲突，第 8 题按授权载荷修订并留存两种口径；第 9 题保留缓存候选，删除动作缺直接证据。完整答案与敏感标识存于本地。

## 2026-11-21 无人机赛前学习

新增[无人机日志、媒体与工具选择](topics/drone-flight-log-forensics.md)，选读[2021 美亚杯团体无人机章节](cases/2021-meiya-drone-xd-wp-methods.md)及[2026 FIC 初赛 Q20](cases/2026-fic-drone-xd-wp-methods.md)。重点区分 TXT/DAT、机载/移动端、文件头/解密帧及时间坐标统计口径；核对工具兼容性和下载版本。状态为作者报告＋工具文档核对，未复验原始检材。

## 2026-11-21 数证准备

[数证取证、差异复核与纠错复盘](cases/20261121093215T-shuzheng-preparation.md)：本地118题条目已输出；双方差异按本场证据逐项检查，Q72/107保留原结论，Q80补后续到账纠正，Q101已纠正对象；Q63原件未确认，Q17/118保留措辞或时区边界；Q68经用户反馈和原字段重读，撤销复核阶段误改、恢复含前导零原串。完成现有digital-forensics分类的技能优化与7项合成检查，不代表官方正确率；原题、凭据和私人原文仅本地保留。


## 2026-11-21 每日学习：Windows PE

新增 [PE 地址定位与构建时间戳边界](topics/pe-address-timestamp-boundaries.md)：依据两份 Microsoft 官方文档，区分 RVA/文件偏移、证书表例外及 REPRO 时间字段。仅文档核对，未运行样本或复验检材；见[学习目录](topics/competition-wp-learning.md)。

## 2026-11-20 DIDCTF 题目导出

[按分类导出题目方法与验证边界](topics/didctf-question-export.md)：已核对站点公开前端，完成本地脚本与合成测试；尚未登录实测。仅归档方法，不上传原题、会话信息或网页脚本。

## 2026-11-20 每日学习：Android CE/DE

新增 [Android FBE 存储与证据覆盖](topics/android-fbe-ce-de-evidence-scope.md)，依据两份近期更新的 Android 官方文档，区分锁屏、首次解锁、CE/DE 与多用户采集范围。仅文档核对，未连接设备或复验检材；阅读范围与运行状态见[学习目录](topics/competition-wp-learning.md)。

## 2026-11-19 学习补跑：systemd journal

新增 [journal 时间与 JSON 导出边界](topics/systemd-journal-time-export-boundaries.md)：选读两份 v255 官方文档，未执行命令或复验检材。今日自动轮次因工作区路由超时终止，本次在用户询问后补跑；状态及限制见[学习目录](topics/competition-wp-learning.md)，不表示自动化故障已修复。

## 2026-11-18 每日学习：NTFS USN

新增 [USN 变长记录、原因位与日志实例边界](topics/ntfs-usn-record-boundaries.md)，依据两份 Microsoft 官方文档；六组合成字节解析测试通过，未采集卷日志或复验原始检材。已纳入[学习目录](topics/competition-wp-learning.md)及本地按需索引。

## 2026-11-17 美亚杯经验分享资料

[经验分享资料导航与知识点清单](topics/2026-meiya-experience-sharing-materials.md)：面向11月14日个人赛和团体赛的分享选材，汇总10个案例卡、可用展示素材、备赛与提交复盘及一手资料入口。仅整理已有WP与部分官方文档，未制作PPT、未重新分析检材；保留内部核验、成员复现、未决和自制实验边界。

## 2026-11-17 每日学习：SQLite WAL 与 TCP 分析

新增 [WAL 有效帧与提交边界](topics/sqlite-wal-commit-validation.md)及 [Wireshark TCP 分析标记边界](topics/wireshark-tcp-analysis-boundaries.md)，补充现有离线字段语义专题。SQLite 3.50.4 自制样例的四项断言通过；TCP 部分仅官方文档交叉核对，均非原始检材复验。[学习目录](topics/competition-wp-learning.md)记录阅读范围、验证局限及本轮 digital_forensics 子代理实际启动；不声称准确率提升。

## 2026-11-16 取证知识每日学习

[学习目录与方法索引](topics/competition-wp-learning.md)：已配置每日北京时间09:00检索取证知识点、实战经验、案例、官方文档和近期及往届WP，不限比赛材料。首批选读2026西电长安杯、2026平航杯和2025美亚杯个人赛，保存三份署名摘要与六条参考路径，另补[Volatility符号匹配](topics/volatility3-symbol-matching.md)官方文档知识，保持官方题解/原作者报告/争议状态。未取得原检材复验；2024美亚杯页面超时待重试。方法已接入本机 digital_forensics 的按需索引，配置与链接校验通过，不声称准确率已提升。

## 2026-11-14 下午团体赛（赛后WP）

新增[答辩知识点与操作步骤](cases/20261114132840G-meiya-team-preparation.md#答辩知识点与步骤赛后讲解)：按知识点、定位、操作、核验和边界整理八个专题，供已有工作讲解，不代表重新分析或现场复验。

[完整脱敏WP与证据复盘](cases/20261114132840G-meiya-team-preparation.md)：用户已结束比赛并明确授权写WP、上传及清理。覆盖Q73—291共219题，Q1—72取消；冻结快照158题正式复核、19题成员复现待主复核、42题未决，不代表官方判题正确率。WP保留COM-02解压状态恢复、WSL与PostgreSQL离线复现、Chat ID纠错、Hermes路由、零宽字符、NAS重建及题证冲突。

实际原模板回读为131张、对应131题，158题中仍缺27图；来源登记为2张火眼、45张SQLite终端、33张记事本、27张Python原始来源解析器终端、24张PowerShell终端，不称全部火眼截图。仅公开脱敏文字，原始检材和未脱敏截图不上传。skill改进及清理边界见[GES流程赛后补记](topics/ges-windows-forensics-sop.md)。用户随后确认保留填写模板并删除本场资料；七个确认目标已删除并核查，131图模板保留。A盘原检材未挂载未删，临时复盘目录删除被自动审批拦截仍保留，详见WP清理结果。

## 2026-11-14 美亚杯个人赛 WP（赛后复盘）

[证据核验与干扰数据辨别](cases/2026-meiya-individual-evidence-review.md)：用户于北京时间 10:52 停止答案探索；冻结清单版本 128 共 128 条，其中 120 条已核验，Q12、36、37、47、48、70、103、117 共 8 条为待复核候选，不能计作已解决。已授权编写赛后WP，包含128题脱敏步骤、候选边界、超时与截图失败复盘；不公开敏感答案值。用户最终允许剩余题目沿用原查询显示方式并停止重截；模板按 99 张原生新图、22 张现存旧图和 7 张冻结证据复现图合并，不能声称 128 张全为原生软件截图，最终原模板已回读确认128题各一张。无官方判题反馈；仅发布脱敏文字。用户已授权在上传核对后删除本场本地资料，清理结果见案例末尾。

## 2026-11-14 火眼导入前连接检查（历史准备记录）

[火眼 GES 流程与连接检查](topics/ges-windows-forensics-sop.md)：已验证本机火眼 4.10.0 运行、CLI 可执行；用户建案后案件 API 已连通且检材数为0，空案件的自动 init 仍报错。当时未收到检材、未导入；保留前后状态及初始化限制。此处为准备阶段历史记录，后续导入和分析进展见上述个人赛案例。

## 2026-11-13 美亚杯 AI 干扰数据赛前预演

[AI 干扰、证据核验与同步 WP](topics/meiya-ai-interference-rehearsal-20261113.md)：核查官网最新规则及 OWASP、SQLite、Python、JADX 一手资料；以自制样本完成文件类型、伪提示与隐藏字符、WAL 对照、编码时间、日志交叉复核五步。五张全屏截图及完整 WP 仅留本地；公开页为脱敏方法摘要。**非官方检材、非真题答案，无判题反馈；具体 AI 混淆机制尚未知。**

## 2026-11-13 精武杯零基础分享讲稿

[约10分钟线上经验分享逐字稿](topics/2026-jingwu-beginner-sharing-10min.md)：整合下列六份已归档资料，已按《稿子.txt》改为实操版：给出系统文件与数据库定位、JADX/IDA搜索、包内配置检查和Wireshark过滤式。含约10分钟分段时间、屏幕展示内容及不朗读的来源覆盖和待核实清单；敏感凭据不复述。此为分享材料，不改变原WP的核验状态。

## 2026-11-13 归档：SPEEDCoding程序分析参考WP

根据用户提供的三篇微信文章HTML保存件整理为署名方法摘要与逐题索引，覆盖Q109—150共42题；不是42题已验证，不替换已有检材结论。公众号SPEEDCoding，网页作者字段李逍遥。各页保留原文链接、发布日期、对象和核验边界。

| 参考案例 | 覆盖范围 | 需要保留的限制 |
| --- | --- | --- |
| [APK程序分析](cases/2026-jingwu-apk-109-120-speedcoding.md) | Q109—120，共12题 | Q110壳名称为候选；Q109日期证据、Q119实际行为等仍需核验；其余为原WP报告，未独立复验。 |
| [HAP与IPA逆向](cases/2026-jingwu-hap-ipa-121-140-speedcoding.md) | HAP Q121—135；IPA Q136—140，共20题 | Q123等配置结论未验证实际状态；Q131计数口径、Q134端点排除范围待复核；IPA原作者未动态调试。 |
| [恶意程序分析](cases/2026-jingwu-malware-141-150-speedcoding.md) | Q141—150，共10题 | Q142文件名拼写、Q146实际函数计数待复核；Q147/Q149为候选；Q150未给出解答，题干flags仅为示例。 |

仅发布脱敏文字与知识点，不上传原HTML、截图或恶意样本。凭据、解密密钥和私密邀请链接已省略，恶意通信地址采用失活表示。本次未运行样本、未访问通信目标、未逐张复核截图，也未取得判题反馈。

## 2026-11-13 归档：2026 精武杯三份用户 WP

仅据用户上传的三份报告整理，未重新运行检材、未取得判题反馈。原报告中的“已核实/已解”沿用来源状态，不等于本次独立复验或官方答案；未知题目保留未知。

| 公开案例 | 原 WP 覆盖范围与状态 | 敏感信息处理 |
| --- | --- | --- |
| [计算机检材 Q25—58](cases/20261012152359F-jingwu-2026-computer.md) | 18题已核实；Q26—27、30—32、35—39、44—46、56—58待核实。Q34仅为配置；Q58题干截断。 | 邮箱账号、客户端授权码、API Key脱敏 |
| [服务器 Q59—70](cases/2026-jingwu-server-59-70.md) | Q59—66、68—70共11题已解；Q67及Q71—88仍在分析中、未收录答案。 | 管理入口、密码哈希、登录口令、API Key脱敏；DOCX转Markdown |
| [网络流量 Q151—170](cases/2026-jingwu-network-151-170.md) | 14题明确结果；Q161/164/165/167未证实；Q162哈希候选、Q169客户端候选。 | 不附密钥日志及凭据材料；保留非凭据的文件SHA256 |

来源文件名、检材定位、证据字段、帧号及具体限制见各案例页。公开版不附原始未脱敏WP、E01、pcap或解密材料；本次仅更新案例及索引，不改变原有topics分类。

## 2026-10-21 EXSi 服务器镜像取证

[案件20261021162519O：EXSi Server.E01（已确认18题，另有参考冲突）](cases/20261021162519O-esxi-server.md)

案件页已由 GPT 接续更新；已确认、待复核及未解严格分列。敏感密钥已脱敏，详见案件答案。

- [本次解题复盘与skill改进](C:/Users/35124/Documents/取证/ESXi-20261021/wp/本次解题复盘与skill改进.md)（2026-10-21）
- [服务器取证：范围、存储归属与恢复验收](topics/server-forensics-scope-storage-recovery.md)（2026-10-21）

- [ESXi 主机安装时间取证](topics/esxi-install-time.md)（2026-10-21）
- [Linux Samba 与面板日志取证](topics/linux-samba-and-panel-logs.md)（2026-10-21）
- [本地 AI WebUI 会话、Token 与头像取证](topics/openwebui-chat-forensics.md)（2026-10-21）
- [Jellyfin 媒体系统 API 密钥与管理员最后登录](topics/jellyfin-media-api-and-login.md)（2026-10-21）
- [DedeCMS 小说站数据库取证](topics/dedecms-novel-site.md)（2026-10-21）

## 2026-10-21 Windows小说取证

[案件20261014203107C：Q11—25复核（Q13已纠正，Q22起算有保留）](cases/20261014203107C-windows-novel.md)

方法条目见 topics/。本次由DeepSeek起草、GPT复核归档；不得复用局部120章统计为全库结论。

- [参考WP复核与错因：名称、日期、字符范围、缺答](topics/forensic-wp-review-pitfalls.md)（2026-10-21）

- 完整版WP更新：Q13=2946354、Q17=Floorp、Q22参考=10月30日；详见复核错因条目。

- HTML全解复核：14题一致；Q22的29/30日参考冲突，保留31日条件推算，状态待确认。见复核错因条目。

## 2026-10-22 Android 手机镜像取证

[案件20261022195255R：黄志远、方俊郎手机（已确认12题，另Q04/Q10待复核）](cases/20261022195255R-android-phones.md)

两部手机 E01（黄志远 eid=1、方俊郎 eid=2）经火眼解析；案件页只收录 `verified.json` 已确认条目，未复核题不写入结论。已确认：Q01 短视频应用 4 款、Q02 “龙虾”包名、Q03 首启时间、Q05 Discord 控制 PC agent、Q06 版本、Q07 登录用户名（含末尾点 `test901234.`）、Q08 配对码（已脱敏）、Q09 可见实际扫描目标 1 个（原3已纠正）、Q11 登录密码（已脱敏，双重 SHA-256 复算）、Q12 向“军师”发送文件 2 个、Q13 理财应用 4 款、Q14 优质客户判定应用包名；应用清单以应用列表、APK 列表、packages.list 三源互证，Discord 身份与控制链以 APK/账户信息/消息库互证，内部通联以 SQLCipher 库只读复核。

- [Android 应用取证（GES）：清单、版本、账号与聊天数据](topics/android-app-forensics-ges.md)（2026-10-22）。2026-12-04 补充包名、账号目录、WAL、媒体留存与行数差的术语说明。


- 2026-10-22：[手机14题WP对照](cases/20261022195255R-wp-review.md)：Q09改1；Q06/Q07保留原始字段差异；Q04/Q10仍待复核。

- [离线取证字段语义与交叉核验](topics/offline-evidence-semantics.md)：来自本场证据解释经验；不包含比赛临时规则。

- 本场答辩详细操作与追问：见[团体赛案例补充](cases/20261114132840G-meiya-team-preparation.md#答辩详细操作与追问2026-11-14)，含字段定位、查询示例、恢复校验和未复核边界；原值仅本地保留。

- 团体赛详细WP已扩展[219题逐题步骤](cases/20261114132840G-meiya-team-preparation.md#逐题记录)：每题列出定位、操作步骤、验证要点、易错点和核验状态；本地保留含恢复原值及131张模板原图的图文版，公开仓库不包含这些原值或截图。

- 2026-11-26 [手机与手表的步数为何对不上](topics/health-connect-steps-provenance.md)。Android Health Connect 来源、活动区间与聚合去重，官方文档核对。
