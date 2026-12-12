# 旧解析、索引覆盖和复核版本检查

仅在已有结构化记录、需要复用旧解析、合并跨检材零命中或批量签收时按需使用 [review_checks.py](../scripts/review_checks.py)。普通咨询、单项读取与排版不建清单。下列字段是交接记录，不是产品参数。按实际证据填写，未知值保留 null，勿为通过检查填写猜测值。

在统一入口目录中，用 Python 3.10 或更高版本运行 `python -B scripts/review_checks.py <检查名>`，从标准输入读一个 UTF-8 JSON 对象。脚本只比对传入的元数据，不读检材、不计算摘要、不连接产品、不写文件。输出 `metadata_ok` 及检查名。退出码 0 表示字段条件满足，1 表示有缺口或冲突，2 表示输入错误。失败时查看相应字段和原记录，继续独立工作。通过后仍须核对来源真实性、语义与交付物。

## identity

`registered` 是旧登记，`current` 是当前输入。先确定同一案件和目标检材，核对 eid 与解析批次。两侧均传入真实案件唯一标识 `case_key` 和完整 `path`。同一路径有多条记录时逐一核实，无法唯一确定则不复用。比较有记录的 `size`（字节）、`version`、`acquisition_id`（每次采集的唯一标识，不是文件名、路径或可复用的 eid）及已有同算法摘要 `md5`、`sha1`、`sha256`。至少一项独立采集标识或现有摘要匹配，且可比信息无冲突，才进入复用核验。已知重采、替换、时间矛盾或解析批次未确认时始终停用旧解析。不得为运行本检查新算摘要。

## keyword

按题目确定 `expected` 中的全部范围 ID，不能从命中列表反推。`scopes` 以这些 ID 为键，记录相同过滤条件下各范围聚合后的 keyword 查询状态。保留检索范围、分页痕迹和失败原因，任一页失败或被截断时整个范围保留相应错误。以下为单个虚构范围的最小样例。

```json
{"expected":["demo-A"],"scopes":{"demo-A":{"exit_code":0,"total":0,"next_offset":null,"source_complete":true,"index_state":"current","index_coverage":"covered"}}}
```

仅在范围和过滤条件已核准且所有范围检查通过时，说明指定范围内未命中。零命中不证明事件没有发生。正向命中按来源逐条核实，不经过本项判定。

## review

传入当前正式答案的 `revision`（非负整数）及嵌套的 `review`。`analyst`、`reviewer` 使用真实且可区分的执行主体标识，不能用相同模型名称或别名充数。`method` 记录实际动作，`reviewed_at` 为带时区的 ISO 8601 时间，`evidence_paths` 为可回查位置列表。`result` 仅独立通过时为 `passed`，`source_revision` 必须对应本题版本。改值、撤回或版本变化后重审。

## closeout 和 consumed

- `closeout` 输入 `{"state": ...}`。在确认全题单已覆盖后，检查 `pending_dispatch`、`in_progress`、`pending_review` 均为零，`stop_reason` 为 null，`final_revision` 与已发布清单 `revision` 一致。可明确记为待补证的题仍保留缺口。到期或叫停单独冻结，不能以中断代替正常收尾。
- `consumed` 输入 `{"state": ..., "acknowledgements": ...}`，在上述条件外检查 `analysis_complete` 及 `consumers` 中每个授权写入者回报的版本。`acknowledgements` 是从各写入者实际进度汇总的“角色 ID 到已消费清单版本”映射。未分配消费者时使用空列表和空映射，只表示无待消费任务。另查实际产物以及需要的远端提交和回读状态。

脚本维护后可从统一入口目录运行 `python -B -m unittest discover -s tests -v` 回放合成样例。
