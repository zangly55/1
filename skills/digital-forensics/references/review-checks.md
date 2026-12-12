# 复核旧解析、检索覆盖和正式答卷

有结构化记录时，按当前目标选择 [核验脚本](../scripts/review_checks.py) 的一项检查。普通咨询、单项读取和纯排版无需建清单。下列名称约定交接数据的格式，不向取证产品新增参数。

| 当前目标 | 检查名 | 通过后还要核实什么 |
| --- | --- | --- |
| 判断旧解析是否可能复用 | `identity` | 案件绑定、采集记录和真实解析状态 |
| 说明指定范围内关键词零命中 | `keyword` | 预期范围、过滤内容和各页记录 |
| 核对一题的独立复核记录 | `review` | 复核者实际看过的来源及结论 |
| 确认队长可以结束本阶段 | `closeout` | 全题单覆盖情况 |
| 比对完整题单、正式答案与复核清单 | `snapshot` | 逐题原值、统计口径和交付物 |
| 核对已授权写入者确认的版本 | `consumed` | 实际产物、需要的远端提交和回读 |

在统一入口目录运行 `python -B scripts/review_checks.py <检查名>`，使用 Python 3.10 或更高版本，从标准输入读取一个 UTF-8 JSON 对象。只传必要元数据，可用稳定的本地记录编号代替敏感定位。脚本不会打开检材、计算摘要、接入产品或写文件。不要为了通过检查填入猜测值。

返回 JSON 中的 `metadata_ok` 只说明所传字段是否符合约定。退出码 0 表示满足条件，1 表示有缺口或冲突，2 表示输入格式错误。冲突时返回第一处 `reason` 和 `field`，不回显输入值。下标从 0 起，`scopes[1]` 对应 `expected` 的第二项，`acknowledgements[0]` 对应 `consumers` 的第一项。先回查原记录再修正并复跑，其他独立工作可继续。

## identity

`registered` 是旧登记，`current` 是当前输入。两侧都传入真实案件唯一标识 `case_key` 和完整绝对路径 `path`。同一路径有多条记录时逐一核实，无法唯一确定则不复用。

- 对比两侧均有记录的 `size`（字节）、`version`、`acquisition_id` 和既有同算法摘要 `md5`、`sha1`、`sha256`。至少有一项采集唯一标识或已有摘要匹配，且可比字段无冲突，才进入复用核验。采集标识须能区分每次采集，不能用文件名、路径、案件号、解析批次或可复用的 eid 代填。脚本会排除与已提供字段明显重复的标识，仍需核实编号的实际含义。无需新算摘要。
- 先确认案件号、eid 与解析批次。若提供 `case_number`、`cid`、`eid`、`parse_batch` 任一绑定字段，两侧该字段须同类型同值。`sample_replaced`、`reacquired`、`time_conflict` 如有记录须为 false，`batch_confirmed`、`parse_complete` 如有记录须为 true。缺省字段未被核验。已知替换、重采、时间矛盾或批次不明时停用旧解析。

## keyword

`expected` 列出题目要求的全部范围 ID，不能从命中记录反推。`scopes` 按 ID 保存各范围聚合后的关键词查询状态。同一组使用相同过滤条件，保留分页痕迹和各页失败原因。下例只覆盖一个虚构范围。

```json
{"expected":["demo-A"],"scopes":{"demo-A":{"exit_code":0,"total":0,"next_offset":null,"source_complete":true,"index_state":"current","index_coverage":"covered"}}}
```

如果记录了 `scope_id`，它应和所在范围一致。提供 `filter_id` 时各范围都须提供相同过滤条件标识。可选 `status` 使用 `success`、`ok` 或 `completed`，`success`、`question_scope_complete` 为 true，`truncated`、`timed_out`、`has_more` 为 false，`returned`、`failed_pages`、`skipped_pages` 为零，`matches` 为空数组。错误和截断原因非空时停止合并。任一页失败或被截断时须保留该状态，不能只拿末页做检查。

通过后只能说明经核准的范围和条件下未命中。零命中不证明事件没有发生。正向命中逐条回查来源，不使用本项判定。

## review

传入正式答案的 `revision`（非负整数）和嵌套的 `review`。`analyst`、`reviewer` 使用实际执行主体的不同标识。另有 `analyst_id` 和 `reviewer_id` 时成对提供。标识会检查全半角、大小写等常见等价写法，无法仅凭名称识别所有别名。`method` 记录实际动作，`reviewed_at` 用带时区的日期时间，如 `2026-12-12T09:20:00+08:00`。`evidence_paths` 列出可回查位置。只有独立通过时 `result` 才为 `passed`，`source_revision` 必须等于本题版本。改值、撤回或版本变化后重审。

## closeout 和 consumed

- `closeout` 接收 `{"state": ...}`。`pending_dispatch`、`in_progress` 和 `pending_review` 都为零，`stop_reason` 为 null，`final_revision` 等于已发布清单的 `revision`。初始版本 0 不代表已发布。合入交接记录时，`pending_members` 与 `unconfirmed_stops` 不能再有未完的分析任务。到期或叫停应单独冻结。
- `consumed` 接收 `{"state": ..., "acknowledgements": ...}`。在上述条件外，须已标记 `analysis_complete=true`，且 `acknowledgements` 中的角色 ID 集合与 `consumers` 完全一致，每个值为实际读取的最终清单版本。没有分配消费者时分别传空映射和空列表，只表示无待消费任务。

## snapshot

队长在本阶段发布后，用原题单 `expected`、同一时点的正式答案摘要 `answers` 和 `verified.json` 的清单字段 `state` 交叉核对。各 ID 用可区分的字符串，不依赖大小写或全半角区分。只提交核对所需的字段，无需传答案正文、原始输出或检材。下面的示例中清单版本为 5，第一题的答案版本为 2，第二题仍未解。

```json
{
  "expected": ["Q1", "Q2"],
  "answers": [
    {
      "question_id": "Q1", "revision": 2, "status": "solved",
      "answer_file": "answer/Q1.json", "evidence_paths": ["demo:L1"],
      "review": {
        "analyst": "A", "reviewer": "B", "method": "核对来源行",
        "reviewed_at": "2026-12-12T09:20:00+08:00", "source_revision": 2,
        "result": "passed", "evidence_paths": ["demo:L2"]
      }
    },
    {"question_id": "Q2", "revision": 1, "status": "unsolved"}
  ],
  "state": {
    "revision": 5, "final_revision": 5, "analysis_complete": true,
    "pending_dispatch": 0, "in_progress": 0, "pending_review": 0, "stop_reason": null,
    "needs_review": [], "skipped_ids": [], "all_questions_resolved": false,
    "verified": [{
      "question_id": "Q1", "revision": 2, "verified_by": "B",
      "review": {
        "analyst": "A", "reviewer": "B", "method": "核对来源行",
        "reviewed_at": "2026-12-12T09:20:00+08:00", "source_revision": 2,
        "result": "passed", "evidence_paths": ["demo:L2"]
      }
    }]
  }
}
```

- 每个原题号只出现一次。`verified` 恰好覆盖 `solved` 集合，条目使用本题版本和同一份复核记录。兼容字段 `verified_by` 须对应实际复核者。已解题各有独立的 `answer_file`，保留分析依据和复核依据。给出 `case_key` 时，清单与全部正式答案使用同一案件标识。
- `needs_review`、`skipped_ids` 和可选的 `unsolved_ids` 均传题号列表。用户排除的题用 `skipped` 并写明 `skip_reason`。可选 `counts` 按 `solved`、`needs_review`、`unsolved`、`skipped` 四项传入真实计数。
- `analysis_complete=true` 允许保留已明确处置的缺口。仅当至少有一题有效且所有有效题均已解决时，`all_questions_resolved` 才是 true。通过后另按授权核对消费和实物。脚本不能发现未更新版本号的正文改动，交付前仍须逐题对照原值。

## 维护验证

从统一入口目录运行 `python -B -m unittest discover -s tests -v`。用合成数据回放已发布示例、矛盾记录与交接缺口。笔录导出测试单独在 Word 模块目录运行，依赖 `python-docx`。
