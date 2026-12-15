# 2026 西电长安杯：选读方法摘要

- 来源：[官方题解](https://forensics.xidian.edu.cn/writeups/ChanganCup2026/)；出题人 NoahTie，题解作者 NoahTie、BlackBird、Track @ XD-Forensics。原页声明 CC BY-NC-SA 4.0。
- 赛事年份：2026；发布日期未确认；检索日期：2026-11-16。
- 范围：手机 Q02、云服务器 Q10—13；仅选读上述文字，不是整份题解或逐图核验。
- 状态：官方题解报告；本次未取得检材、未复验答案。

## 提炼的参考路径

- 手机 Q02：原文从 Wi-Fi 解析记录回到 WifiConfigStore.xml，按 SSID 查 RandomizedMacAddress。使用时先确认真实 Android 路径和该网络配置，不能把随机地址当物理网卡地址。
- 服务器 Q10—13：原文结合 Shell 历史、Vim 临时文件与服务日志定位配置变更；旧端口从历史监听记录寻找。

## 本次复用约束

临时文件是待核线索，不能单独证明崩溃；配置值也不能单独证明实际监听。核对原始时间、事件语义和版本后才应用。公开页省略具体答案、凭据、设备标识与样本下载信息。

## 2026-12-15 题意与取值复核

本次选读[西电 2026 长安杯官方题解](https://forensics.xidian.edu.cn/writeups/ChanganCup2026/)。出题人 NoahTie，题解作者 NoahTie、BlackBird、Track（XD-Forensics）。原页标注 CC BY-NC-SA 4.0。下文为方法摘要和读图笔记，题号按六组顺序连续计数。只核对公开答案栏、说明和所列原图，未独立复验检材，也未验证判题器的接受范围。

- [第 6 题](https://forensics.xidian.edu.cn/writeups/ChanganCup2026/#06-wan-ip)和第 8 题都涉及接口地址。应逐项记录接口、本机分配值与外部观测值的来源，避免混用。
- [第 10 题](https://forensics.xidian.edu.cn/writeups/ChanganCup2026/#10-wifi-hhmmss)按设备统计字段核对连接总时长。首末日志的时间差只描述两条记录之间的间隔。先确认设备和会话，再判断两种量是否相同。
- 第 24、57、83 题分别涉及记录的存储形式与账户状态、网络编号与显示名称、设备安装的应用与实际登录账户的归属。三类判断都需要核对字段含义。
- [第 70 题](https://forensics.xidian.edu.cn/writeups/ChanganCup2026/#27-mega-b411_filehash_blacklistcsv)应注明参与比对的文件范围、摘要算法和去重依据。第 89、100 题分别区分保存与发送、本地存在与远端收到。
- [第 19 题原图](https://forensics.xidian.edu.cn/assets/images/writeups/ChanganCup2026/Pasted%20image%2020260922001352.png)保留内核版本后缀。[第 107 题原图](https://forensics.xidian.edu.cn/assets/images/writeups/ChanganCup2026/Pasted%20image%2020260922165253.png)的第二个启动项包含版本，答案栏省略了版本。[第 111 题原图](https://forensics.xidian.edu.cn/assets/images/writeups/ChanganCup2026/Pasted%20image%2020261031194145.png)高亮的文件名和答案栏写法不同。后两题应分别记录图中文字、答案栏及判定限度。
- 第 112、113 题要区分产品和底层引擎的版本，核对运行时实际启用的预置扩展。资源目录只提供待核对象。

跨题方法见[答卷复核中的字段与事件](../topics/forensic-wp-review-pitfalls.md#2026-12-15-答卷复核中的字段与事件)。
