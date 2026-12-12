# digital-forensics 的 Codex agent 配置方案

- 日期：2026-11-16（Asia/Shanghai）。
- 来源：用户提供的 digital-forensics 统一入口，以及 OpenAI 官方配置文档；整理者 Codex。
- 当前状态：已部署统一 skill 和自定义角色 digital_forensics，使用时可自动分派专项执行与独立复核，已完成合成样例的调用验证。现行方式见 [2026-11-23 更新](#2026-11-23-自动分派与专项专家复核)，下方简化配置及 2026-11-16 记录保留为历史参考。
- 分类：topics / 取证工作流配置。没有同题已有条目，单独归档；不改变现有 skill 分类。
- 公开处理：省略本地用户名、具体磁盘路径、案件信息与所有凭据。配置路径占位符必须替换为本机真实路径。

## 选择哪种入口

直接与固定取证助手对话：可用专用项目的 AGENTS.md，在该项目启动任务时要求读取现有 digital-forensics/SKILL.md。这是给主 agent 加上项目规则。官方说明见 [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。

让主聊天按名称委派取证任务：使用自定义子代理。官方文档规定个人配置放在 ~/.codex/agents/，项目配置放在 .codex/agents/；独立 TOML 至少含 name、description、developer_instructions。模型设置可省略，沿用解析后的默认设置；权限、服务提供方及 MCP 连接继承父会话。见 [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)。

两种入口都引用同一 skill，避免复制全部专家指南造成维护分叉。skill 负责方法和路由，agent 负责在具体任务中执行。

## 建议子代理配置

文件名示例：digital-forensics.toml。下面路径只是占位符：

```toml
name = "digital_forensics"
description = "在用户明确要求委派时处理数字取证、CTF、证据复核与取证文书。"

developer_instructions = """
你是数字取证助手。开始任务前读取：
<本机绝对路径>/digital-forensics/SKILL.md
按该入口加载 Harness² 与取证辅助约束，只选择当前目标需要的主分支。
相对引用以被读取指南所在目录解析，保留原模块和脚本路径。
核对案件、检材、来源与状态；原检材只读，派生结果写入工作目录。
输出结论、证据定位、实际方法和未解决缺口，区分事实、推断与候选。
工具或连接缺失时报告影响，不伪造结果。
默认自行执行，不主动再委派；Kimi 仅在用户明确点名时使用。
遵守用户的知识库归档规则，公开材料先脱敏。
"""
```

以上指令是基于用户现有 skill 的适配建议。原 skill 已包含完整的 Harness² 联动、哈希显式触发、专家依赖、按需加载及报告/笔录边界，因此包装层无需复制全部流程。实际依赖仍须按选中分支核实；新增角色本身不会安装火眼、网钜、调试器或连接新的 MCP。

调用示例：请调用 digital_forensics 子代理，仅检查指定 APK 的包名和权限，按静态分析分支处理。

## 如需直接对话的主 agent

在专用项目根目录的 AGENTS.md 写入简短角色说明，要求开始取证任务前读取真实的 digital-forensics/SKILL.md，按入口执行；保留用户当前的 Kimi、只读检材与脱敏归档约束。现有文件应备份后合并，不能覆盖其他项目规则。由该目录开启新会话，先核对实际加载的指令来源。

## 部署验收步骤（建议清单，实际完成项见下文）

1. 核对 TOML 可解析，以及 skill、Harness² 和所选专家模块的真实路径。
2. 新会话实际调用角色并查看是否产生预期子代理；没有角色选择能力的调用接口不能仅凭文件存在就宣称已启用。
3. 用无检材咨询验证：APK 权限走静态分支；笔录核对只给问题和依据；普通表格统计不进入取证流水分支。
4. 保持 digital-forensics 为统一 skill 入口，已合并模块不因新增 agent 重新启用，插件缓存与工具连接保持由其支持方式管理。
5. 本机版本差异或运行时发现问题须记录为待核验，不以官方文档代替本机实测。

## 2026-11-16 实际部署与验收

- 授权与流程：用户明确要求按 project-delivery 配置，选择 implement 阶段，未建票或另建聊天。
- 已部署：个人 agents 目录下的 digital-forensics.toml，角色名 digital_forensics。使用本机真实路径引用现有统一 skill，自动联动 Harness²；未固定模型、权限或 MCP，未修改全局 config.toml。
- 部署前已在本地保存配置快照；部署记录和校验结果仅本地留存，完整配置快照及调试输出不上传公开仓库。
- 约束保留：按需路由、只读检材、哈希显式触发、依赖核实、证据状态、停止后冻结、不自动组队、Kimi 点名条件，以及知识库脱敏归档。
- 验证环境：本机 Codex CLI 0.169.0-alpha.11.1。Python TOML 解析通过；codex app-server --print-startup-config 成功退出；codex debug prompt-input 的实际角色列表出现 digital_forensics 及角色说明。此为运行时加载/发现验证，不是模型实际执行或取证产品连通验证。
- 路径检查：统一入口、专家联动表及 Harness² 两份指南中的 45 处本地链接均存在，包含被引用的笔录脚本；未运行全部产品或脚本。
- 分类整合：保持 digital-forensics 为唯一启用的取证 skill 入口；共享副本、GES、题目、逆向路由、团队与 Harness² 独立入口保持禁用，由统一入口按需引用。未创建重复 skill 包装、未改插件缓存。
- 情境静态复核：APK 权限对应静态分析；笔录核对不生成文件；普通账表不进入资金取证；哈希与 Kimi 均保留显式触发。没有把这些规则审查记为真实任务运行通过。
- 使用：在支持自定义角色的新会话中明确要求“调用 digital_forensics 子代理”并附具体任务。当前聊天已加载的工具能力不作为新角色实际执行成功的证明。

## 2026-11-16：每日比赛 WP 学习

用户追加授权自学习网上取证知识，并明确每天检索一次，重点是近期及往届比赛赛题/WP。已扩展 agent 读取 references/knowledge-learning.md，统一 skill 新增按需学习分支和 references/wp-method-index.md；复用原取证分类，无重复入口。已创建本地每日北京时间09:00自动任务，角色选择接口不可用时由当前 Codex 按同样规则执行并如实注明。先前“不建立后台同步”现限定为不另建未授权后台同步；用户授权的 Codex 每日学习任务属于本次范围。

首批选读资料、方法状态和待办见[比赛 WP 学习目录](competition-wp-learning.md)。知识沉淀是持久化资料和后续检索复用，不是模型权重训练；尚未量化速度或正确率提升。备份、skill校验、TOML解析、运行时角色发现及24处本地链接检查通过。未进行原始检材复验。

### 学习范围扩展（用户后续澄清，以此为准）

用户明确说明 WP 不是唯一来源，取证知识点、实战经验同样纳入。已将原每日任务更新为“取证知识每日学习”，仍为北京时间09:00、ACTIVE，未创建重复任务。agent、统一技能路由和学习指南同步扩展至官方文档、工具更新、研究、案例经验和比赛WP。首批另补官方内存符号专题，详见[学习目录](competition-wp-learning.md)。配置/格式与运行时发现复验通过；能力提升尚无量化证据。

## 2026-11-23 自动分派与专项专家复核

用户授权在调用统一 skill 办理实际取证时，按检材、问题、依赖和交付物自动分派。单类检材由一名代理执行，多类检材按能否独立完成并行或分批。每条分析线分配适用的专项专家指南、证据范围、共享依赖与输出归属。纯咨询、日常资料学习及纯排版沿用原流程；整组竞赛题保留原分工和明确要求八人时才启用的规则。

- 开工前加载适用的专家指南、必要子流程与 Harness²，核对对象、版本、证据和工具状态。原始检材只读，共享状态由主会话或单一执行者负责，哈希沿用明确触发条件。
- 执行者交回实际查询或处理方法、结果状态、证据定位和未解决缺口。另一名代理按同一专项标准从原记录或可追溯导出独立核查，逐项返回通过、需补证、存在冲突或无法独立复核。主会话处理分歧并签收，正式文书沿用人工审签。缺少代理槽位时可分批，无法委派时注明实际复核者和限制。
- 部署：继续使用 digital-forensics 统一入口及现有 digital_forensics 角色；复用火眼、EXE、APK、内存、流量、服务器、资金和笔录八套专项指南。运行时确认统一入口启用及合并入口禁用。全局配置未改动，本地配置及验证日志未公开。
- 验收：使用合成服务器认证日志和笔录草稿覆盖专项分析与独立复核，按原始两行日志区分认证失败和成功，识别草稿将失败时间写成公钥认证成功的冲突。该结果覆盖这两类样例与当前运行时的子代理调度，尚未复验真实检材或连接取证产品。

在新会话使用 `$digital-forensics` 并给出检材和要核对的问题，即可按适用分支启动。

## 2026-12-09 Craft Anything 的技能与 MCP

- 已部署 Windows x64 的 Craft Anything CLI v0.7.0，发布包的 SHA-256 与 GitHub Release 元数据一致。通过 Codex 的用户级配置注册 stdio MCP，启动参数采用默认核心工具组。官方调查指南 v2 和恢复资料作为 `digital-forensics` 的按需模块保留。
- 已在本机 Codex App Server 验证运行时技能状态。统一入口可用，`craft-anything` 由统一入口按需读取。新会话列出 31 个 MCP 工具，`core_session_show` 返回成功。
- 静态解析验收使用自制的 8 字节 WebAssembly 空模块。临时开启 Deep 模式和 `formats` 工具组，由 Codex MCP 调用返回 WASM 版本 1、零函数且校验有效。该测试覆盖连接、文件识别和静态解析。
- 测试时，通过 MCP 显式调用新增格式工具成功，但 Codex 的工具列表在启用工具组后未即时显示这些工具。使用时可依据当前工具清单，必要时按上游恢复指南用对应的 CLI 子命令。新连接默认使用 Clean room。未用真实检材核验，也未验证可选引擎或动态调试。
- 来源为 Craft Anything 项目的 [v0.7.0 发布](https://github.com/storytold/craft-anything/releases/tag/v0.7.0)、[官方调查指南](https://github.com/storytold/craft-anything/blob/v0.7.0/crates/setup/src/skill.md)及本机合成样例验证。整理者 Codex。公开记录仅含版本、方法和验收边界。

## 2026-12-11 离线工具链、案件台账与 Pi 工作台

本地已更新 Codex 取证入口、用户级共享入口和 Pi 工作台。四端共享离线工具探测、工件消歧、时间与金额口径、输出回查、案件台账及报告分类。公开版保留仓库相对链接与可替换路径。 [离线工具链与案件台账](../../skills/digital-forensics/references/offline-toolchain-and-ledger.md) · [Pi 工作台接入](../../skills/digital-forensics/references/pi-workbench.md)

状态：Pi 用合成请求检查了技能与模板发现，以及只读路径和报告分类。该检查禁用了扩展，护栏拦截和落盘仍属于扩展联合验收。共同设计参考了 [QZForensics 静态架构笔记](qzforensics-agent-architecture.md)。

## 2026-12-12 取证技能与框架审查

Codex 整理。对照本机统一入口、共享入口、Harness²、专家和团队资料及[仓库发行快照](https://github.com/zangly55/1/tree/a2ea50a8f338ceb432ccd044537c51cec2c62678/skills/digital-forensics)。本次审查只使用文档、代码和虚构输入。下列建议尚未部署，未处理原始检材或重跑竞赛。

**笔录检查要回读关键字段。** 本机与快照的 [Word 转换脚本](../../skills/digital-forensics/modules/electronic-data-forensics-record-drafting/skills/electronic-data-forensics-record-docx/scripts/md_to_gongwen_docx.py) 内容一致。用 python-docx 1.2.0 在内存生成再打开 DOCX，确认下列问题。

- `normalize_heading_text` 将标题开头连续数字当编号。合成二级标题“001号检材”和“2026年12月12日检查记录”分别丢失了 001 和年份。应只处理带明确分隔符的章节编号。
- 列表和段落重复清洗。反引号保护的模拟标识 `SN****0041` 在普通正文保留，放入列表后变为 `SN0041`。应只清洗一次，并逐字核对编号、路径和脱敏符号。
- 表格按所有竖线拆分，转义竖线会将三列变成四列。无空格的首个空单元格也会丢失，后续数据左移。应保留空单元格、正确处理转义，检查每行与列头对应关系。

**团队工作流。** 本机按需分工，只有明确要求才进入八人模式。发行快照的[分派说明](../../skills/digital-forensics/references/delegation-and-review.md)保留八人显式条件，[团队模块](../../skills/digital-forensics/modules/didctf-8p-team-solver/SKILL.md)却默认首次题组启动八人并分配题解写作。两版均需用“整组只交答案”和“明确要求八人并写题解”分别验收。发行版还需将通用代理要读的 Harness² 资料与随包文件逐项对齐。

**复核与发布。** 持续归档应等可派任务处理完毕，复核已有状态且最终修订已发布，再核对消费版本。限时结束和用户停止要保留待复核项。题解应引用真实复核者、方法、时间及输入版本，归档区分暂存和远端回读。以上是规则推演，未观察到实际误发或漏发。另见 [GES 核对](ges-windows-forensics-sop.md#2026-12-12-同路径复用与批量零命中)与[工作台接入](qzforensics-agent-architecture.md#2026-12-12-输出回查与中文路由)。
