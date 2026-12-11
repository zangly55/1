# 离线工具链与案件台账

适用于 Codex、Antigravity、Claude Code 和 Pi。仅在需要离线工具、证据字段核对、长输出回查、台账或报告交接时加载。整理依据为 QZForensics 平台 v1.8 制品、v1.6–1.8 工作流经验及 forensics-master。工具目录来自已检查的部署版本。格式覆盖、依赖和运行能力按当前任务验证。

## 按需探测

将 {QZFORENSICS_ROOT} 替换为获准使用的离线工具包根目录。该目录可能位于可卸载介质。先对所需路径用 `Test-Path -LiteralPath`，再检查版本、依赖和相应格式。工作目录用授权案件目录，原件保持只读。工具缺失时记录缺口，按专家分支允许的等效本地方法处理。

| `{QZFORENSICS_ROOT}/` 下的路径 | 使用边界 |
|---|---|
| `tools/win/qzocr.cmd` | PP-OCRv6 离线 OCR 候选。保留原图、页码或区域和原始识别输出，金额与标识回看图片。 |
| `tools/win/venv/Scripts/python.exe` | 已发现 volatility3、YARA、Capstone、pefile、pycryptodome 包痕迹。实际执行前核对解释器、插件和必要符号。 |
| `tools/win/7-zip/7z.exe` | 先列表，看是否支持当前虚拟盘、分区或容器。派生数据写工作区。 |
| `tools/win/PowerShell7/pwsh.exe`、`runtime/java/bin/java.exe`、`tools/win/x64dbg/` | 因任务需要才用，确认实际版本、目标架构与 MCP 连接状态。动态调试仍按原专项的授权条件。 |

先读取[专家联动与依赖](expert-linkage.md)。下列名称对应 `{QZFORENSICS_ROOT}/skills/<名称>/SKILL.md`，需要哪项就先核对并读取该路径。ForensicDesktop 依赖优先沿既有专项入口确认。QZ 副本可作离线参考，工具参数以当前可用实现为准。

- 内存、流量、SQLite、程序分析依次参考 `analyzing-memory-dumps-with-volatility`、`analyzing-network-traffic-with-wireshark`、`performing-sqlite-database-forensics`、`using-ida-and-x64dbg`。
- 按工件索引 `analyzing-mft-for-deleted-file-recovery`、`analyzing-windows-registry-for-artifacts`、`analyzing-prefetch-files-for-execution-history`、`analyzing-android-phone-backup-tar`、`recover-deleted-postgres-from-disk-image`。需要看上游主索引时读取 `forensics-master`。

## 工件误判与输出回查

- PK 魔数先判断为 ZIP 家族。通过容器目录和结构消歧，APK 看 Manifest 与 DEX，OOXML 看内容类型和文档部件，JAR 看 manifest 与 class，手机备份看清单和目录结构。记录用于判定的路径，保留歧义。
- 镜像导出或打包可能带入主机时区或重写 mtime。保留原始时间字段、单位、来源时区和转换依据。用独立日志或文件系统记录交叉确认，导出文件 mtime 只说明导出副本属性。
- SQLite 同名库可同时出现在 databases/ 与 files/，也可能一空一满。分别记完整路径、schema、目标表行数、WAL 状态与时间覆盖，再选择证据来源。
- 加密 ZIP 若列目录可见文件名，只把它记作目录元数据。正文内容与完整性仍须以实际认证或解析结果为准。
- 金额与数量先定义统计口径，选权威业务字段，保留币种、时间窗、去重键、退款和冲正处理。用明细累加校验汇总，并保留两套口径及差额出处。
- 超长工具输出只返回与当前问题有关的范围和定位。派生全文按授权落盘，记录工具版本、退出码、来源、截取方式与可回查路径。原件字节、凭据和无关个人信息避免进入摘要、外发记录和知识库。

## 工作区 case-ledger.json

现有案件台账优先复用。多步任务确需建账时放在授权工作区，按 `evidence → operations → facts → forensic_entities / forensic_relations → findings → gaps` 维护稳定 ID。未执行、失败、超时和未核验分别记录。可以从上一步 ID 追溯每项结论。

- **evidence / operations**：案件和检材 ID、来源、原件或派生件、大小、作业时间和工具版本。MD5、SHA-1、SHA-256 记录既有或按显式要求取得的值及核验状态。操作记参数、执行状态与产物。
- **facts / 图谱**：事实记表和行、帧号、偏移或原文位置。实体与关系挂事实 ID、核验状态和必要范围。身份合并、资金方向等推断保留依据与冲突。
- **findings / gaps**：检出项链接事实和影响。缺口记录未覆盖对象、阻塞原因、超时及其对结论的限制。

检出项详细检验记录列单项方法、过程与证据。整案综合报告汇总覆盖范围、相互印证、冲突和缺口。正式取证笔录仅记录真实发生的人员、步骤、时间及结果，沿用笔录专家和单位模板。超时、未核实和未完成项显式标注，草稿交独立复核或人工审签。
