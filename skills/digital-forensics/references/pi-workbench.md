# 在 Pi 中使用取证工作台

本文适用于已安装本仓库技能的 Pi。现有工作台可保留原来的宿主入口，在取证分支引用同一份 `digital-forensics/SKILL.md`。 [离线工具与台账](offline-toolchain-and-ledger.md)

1. 让 Pi 发现发行版的 `digital-forensics`。可沿用 Pi 共享技能目录，或在用户设置的 `skills` 中添加该入口的实际路径。其他工具、认证和模型设置按本机现状保留。
2. 按需将 [四个模板](../assets/pi/prompts/) 复制到 `~/.pi/agent/prompts/`。把模板里的 `<DIGITAL_FORENSICS_SKILL>` 替换为本机入口的实际绝对路径。已有同名模板时先比较后合并。
3. 重新启动 Pi 或执行 `/reload`。用合成日志或 SQLite 副本检查 `/forensics`、`/forensics-triage`、`/forensics-verify` 和 `/forensics-report`，确认工具调用范围和证据引用。真实检材进入模型前核对当前服务和数据外发授权。
4. 如果本机另有取证护栏扩展，用它提供的状态命令核对原件保护根目录和输出目录。原件只读规则在任何宿主都适用。对超长输出按派生产物的路径和范围回查。局域网模型断开时停止该取证请求。

本页分发 Markdown 模板和接入说明。护栏扩展、机器配置、provider 凭据和验收检材由各环境自行管理。
