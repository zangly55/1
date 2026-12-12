"""Check metadata supplied on stdin. Never read evidence or echo user-supplied values."""
import argparse
from datetime import datetime
import json
import math
from pathlib import PurePosixPath, PureWindowsPath
import re
import sys
import unicodedata


class Gap(Exception):
    """Only constant field names and numeric positions may appear in diagnostics."""

    def __init__(self, reason, field):
        super().__init__(reason, field)
        self.reason = reason
        self.field = field


def _require(condition, reason, field):
    if not condition:
        raise Gap(reason, field)


def _key(text):
    return unicodedata.normalize("NFKC", text).strip().casefold()


def _label(value):
    if not isinstance(value, str) or any(unicodedata.category(c) in {"Cc", "Cf", "Cs"} for c in value):
        return False
    value = _key(value)
    return (value not in {"", "none", "null", "unknown", "n/a", "tbd", "pending", "未复核",
                          "待确认", "未知", "待核验", "未核实", "待复核", "未填写", "占位",
                          "待核实", "未验证", "无法确认", "待补证", "unverified", "not reviewed"}
            and not value.startswith(("<", "{", "〔待", "[待"))
            and not re.fullmatch(r"[\s*?._—…-]+", value))


def _count(value):
    return type(value) is int and value >= 0


def _ids(values, field, *, empty=False):
    _require(isinstance(values, list) and (empty or values), "expected_list", field)
    seen = set()
    for i, value in enumerate(values):
        _require(_label(value) and value == value.strip(), "missing_id", f"{field}[{i}]")
        _require(_key(value) not in seen, "duplicate_id", f"{field}[{i}]")
        seen.add(_key(value))
    return set(values)


def _identity(registered, current):
    for name, row in (("registered", registered), ("current", current)):
        _require(isinstance(row, dict), "expected_object", name)
        for flag in ("sample_replaced", "reacquired", "time_conflict"):
            _require(row.get(flag, False) is False, "identity_conflict", f"{name}.{flag}")
        for flag in ("batch_confirmed", "parse_complete"):
            _require(row.get(flag, True) is True, "unconfirmed_batch", f"{name}.{flag}")
    for key in ("case_key", "path"):
        _require(_label(registered.get(key)) and registered[key] == current.get(key),
                 "identity_mismatch", key)
    path = current["path"]
    _require(any(p.is_absolute() and ".." not in p.parts for p in (PureWindowsPath(path), PurePosixPath(path))),
             "absolute_path_required", "path")
    # Supplied binding fields must describe the same target on both sides.
    bindings = ("case_number", "cid", "eid", "parse_batch")
    for key in bindings:
        if key in registered or key in current:
            a, b = registered.get(key), current.get(key)
            _require((_count(a) or _label(a)) and type(a) is type(b) and a == b, "binding_mismatch", key)
    confirmed = False
    for key in ("size", "version", "acquisition_id", "md5", "sha1", "sha256"):
        a, b = registered.get(key), current.get(key)
        if a is None or b is None:
            continue
        if key == "size":
            _require(_count(a) and _count(b) and a == b, "identity_mismatch", key)
        elif key in ("acquisition_id", "version"):
            _require(_label(a) and a == b, "identity_mismatch", key)
            if key == "acquisition_id":
                # A repeated path, filename or assignment ID is not independent corroboration.
                aliases = [path, PureWindowsPath(path).name, current["case_key"]]
                aliases.extend(str(current[k]) for k in bindings if k in current)
                confirmed = _key(a) not in {_key(value) for value in aliases}
        else:
            width = {"md5": 32, "sha1": 40, "sha256": 64}[key]
            _require(isinstance(a, str) and isinstance(b, str) and a != "0" * width
                     and re.fullmatch(r"[a-fA-F0-9]{%d}" % width, a) and a.lower() == b.lower(),
                     "digest_mismatch", key)
            confirmed = True
    _require(confirmed, "identity_unconfirmed", "acquisition_id")


def _keyword(expected, scopes):
    ids = _ids(expected, "expected")
    _require(isinstance(scopes, dict) and ids == set(scopes), "scope_mismatch", "scopes")
    filters = []
    for i, name in enumerate(expected):
        row = scopes[name]
        loc = f"scopes[{i}]"
        _require(isinstance(row, dict), "expected_object", loc)
        _require(row.get("scope_id", name) == name, "scope_mismatch", f"{loc}.scope_id")
        if "filter_id" in row:
            _require(_label(row["filter_id"]), "missing_id", f"{loc}.filter_id")
            filters.append(row["filter_id"])
        for key in ("exit_code", "total", "returned", "failed_pages", "skipped_pages"):
            if key in ("exit_code", "total") or key in row:
                _require(_count(row.get(key)) and row[key] == 0, "expected_zero", f"{loc}.{key}")
        for key, value in (("source_complete", True), ("next_offset", None)):
            _require(key in row and row[key] is value, "incomplete_scope", f"{loc}.{key}")
        for key, value in (("truncated", False), ("timed_out", False), ("has_more", False),
                           ("success", True), ("question_scope_complete", True)):
            _require(row.get(key, value) is value, "incomplete_scope", f"{loc}.{key}")
        for key, value in (("index_state", "current"), ("index_coverage", "covered")):
            _require(row.get(key) == value, "index_not_ready", f"{loc}.{key}")
        for key in ("error", "truncation_reason"):
            value = row.get(key)
            _require(value is None or value is False or value == "", "query_issue", f"{loc}.{key}")
        if "status" in row:
            _require(row["status"] in ("success", "ok", "completed"), "query_issue", f"{loc}.status")
        if "matches" in row:
            _require(row["matches"] == [], "unexpected_matches", f"{loc}.matches")
    if filters:
        _require(len(filters) == len(ids) and len(set(filters)) == 1, "filter_mismatch", "scopes.filter_id")


def _review(revision, review):
    _check_review(revision, review, "review")


def _check_review(revision, review, loc):
    _require(isinstance(review, dict), "expected_object", loc)
    _require(_count(revision) and _count(review.get("source_revision")) and review["source_revision"] == revision,
             "review_revision_mismatch", f"{loc}.source_revision")
    for key in ("analyst", "reviewer", "method", "reviewed_at"):
        _require(_label(review.get(key)), "missing_detail", f"{loc}.{key}")
    _require(_key(review["analyst"]) != _key(review["reviewer"]), "self_review", f"{loc}.reviewer")
    if "analyst_id" in review or "reviewer_id" in review:
        _ids([review.get("analyst_id"), review.get("reviewer_id")], f"{loc}.agent_ids")
    stamp = review["reviewed_at"]
    _require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}[T ][0-9]{2}:[0-9]{2}(:[0-9]{2}(\.[0-9]+)?)?"
                          r"(Z|[+-]([01][0-9]|2[0-3]):[0-5][0-9])", stamp),
             "bad_timestamp", f"{loc}.reviewed_at")
    try:
        datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except ValueError:
        raise Gap("bad_timestamp", f"{loc}.reviewed_at") from None
    _require(review.get("result") == "passed", "review_not_passed", f"{loc}.result")
    refs = review.get("evidence_paths")
    _require(isinstance(refs, list) and refs and all(map(_label, refs)), "missing_reference", f"{loc}.evidence_paths")


def _closeout(state):
    _require(isinstance(state, dict), "expected_object", "state")
    _require(state.get("stop_reason", False) is None, "interrupted_or_unknown", "state.stop_reason")
    for key in ("pending_dispatch", "in_progress", "pending_review"):
        _require(_count(state.get(key)) and state[key] == 0, "open_or_unknown", f"state.{key}")
    for key in ("pending_members", "unconfirmed_stops"):
        _require(state.get(key, []) == [], "open_or_unknown", f"state.{key}")
    _require(_count(state.get("revision")) and state["revision"] > 0, "unpublished", "state.revision")
    _require(_count(state.get("final_revision")) and state["final_revision"] == state["revision"],
             "stale_final", "state.final_revision")


def _consumed(state, acknowledgements):
    _closeout(state)
    _require(state.get("analysis_complete") is True, "not_final", "state.analysis_complete")
    consumers = _ids(state.get("consumers"), "state.consumers", empty=True)
    _require(isinstance(acknowledgements, dict) and set(acknowledgements) == consumers,
             "consumer_mismatch", "acknowledgements")
    for i, name in enumerate(state["consumers"]):
        _require(_count(acknowledgements[name]) and acknowledgements[name] == state["final_revision"],
                 "stale_receipt", f"acknowledgements[{i}]")


def _rows(rows, name):
    _require(isinstance(rows, list), "expected_list", name)
    ids = []
    for i, row in enumerate(rows):
        _require(isinstance(row, dict), "expected_object", f"{name}[{i}]")
        ids.append(row.get("question_id"))
    _ids(ids, name, empty=True)
    return {qid: (row, f"{name}[{i}]") for i, (qid, row) in enumerate(zip(ids, rows))}


def _snapshot(expected, answers, state):
    """Compare one final answer snapshot with the original question list and verified manifest."""
    _closeout(state)
    _require(state.get("analysis_complete") is True, "not_final", "state.analysis_complete")
    ids = _ids(expected, "expected")
    official = _rows(answers, "answers")
    verified = _rows(state.get("verified"), "state.verified")
    _require(ids == set(official), "question_mismatch", "answers")
    groups = {key: set() for key in ("solved", "needs_review", "unsolved", "skipped")}
    if "case_key" in state:
        _require(_label(state["case_key"]), "missing_id", "state.case_key")
    files = set()
    for qid, (row, loc) in official.items():
        status = row.get("status")
        _require(isinstance(status, str) and status in groups, "invalid_status", f"{loc}.status")
        groups[status].add(qid)
        _require(_count(row.get("revision")), "missing_revision", f"{loc}.revision")
        if "case_key" in row or "case_key" in state:
            _require("case_key" in state and row.get("case_key") == state["case_key"],
                     "case_mismatch", f"{loc}.case_key")
        if status == "skipped":
            _require(_label(row.get("skip_reason")), "missing_detail", f"{loc}.skip_reason")
        if status != "solved":
            continue
        _require(qid in verified, "missing_verification", loc)
        record, target = verified[qid]
        _require(record.get("status", "solved") == "solved", "invalid_status", f"{target}.status")
        _require(_count(record.get("revision")) and record["revision"] == row["revision"],
                 "answer_revision_mismatch", f"{target}.revision")
        _require(_label(row.get("answer_file")), "missing_reference", f"{loc}.answer_file")
        _require(row["answer_file"] not in files, "duplicate_file", f"{loc}.answer_file")
        files.add(row["answer_file"])
        refs = row.get("evidence_paths")
        _require(isinstance(refs, list) and refs and all(map(_label, refs)), "missing_reference", f"{loc}.evidence_paths")
        review = row.get("review")
        _check_review(row["revision"], review, f"{loc}.review")
        for obj, base in ((record, target), (review, f"{loc}.review")):
            if "case_key" in obj:
                _require("case_key" in state and obj["case_key"] == state["case_key"], "case_mismatch", f"{base}.case_key")
            _require(obj.get("question_id", qid) == qid, "question_mismatch", f"{base}.question_id")
            _require(obj.get("answer_file", row["answer_file"]) == row["answer_file"],
                     "reference_mismatch", f"{base}.answer_file")
        _require(record.get("evidence_paths", refs) == refs, "reference_mismatch", f"{target}.evidence_paths")
        _require(row.get("verified_by", review["reviewer"]) == review["reviewer"],
                 "reviewer_mismatch", f"{loc}.verified_by")
        _require(record.get("verified_by", review["reviewer"]) == review["reviewer"],
                 "reviewer_mismatch", f"{target}.verified_by")
        # JSON true and 1 must not compare equal in two copied review records.
        _require(json.dumps(record.get("review"), sort_keys=True) == json.dumps(review, sort_keys=True),
                 "review_mismatch", f"{target}.review")
    _require(groups["solved"] == set(verified), "verification_mismatch", "state.verified")
    for status, key in (("needs_review", "needs_review"), ("skipped", "skipped_ids"), ("unsolved", "unsolved_ids")):
        if status != "unsolved" or key in state:
            _require(_ids(state.get(key), f"state.{key}", empty=True) == groups[status],
                     "status_mismatch", f"state.{key}")
    resolved = bool(groups["solved"]) and groups["solved"] == ids - groups["skipped"]
    _require(state.get("all_questions_resolved") is resolved, "resolution_mismatch", "state.all_questions_resolved")
    if "counts" in state:
        counts = state["counts"]
        _require(isinstance(counts, dict) and set(counts) == set(groups), "count_mismatch", "state.counts")
        for status, items in groups.items():
            _require(_count(counts[status]) and counts[status] == len(items),
                     "count_mismatch", f"state.counts.{status}")


def _boolean(check):
    def run(*args, **kwargs):
        try:
            check(*args, **kwargs)
        except (Gap, TypeError, ValueError, RecursionError):
            return False
        return True
    run.__name__ = check.__name__.lstrip("_")
    run.validate = check
    return run


# Keep the original boolean API for callers that do not need diagnostics.
identity = _boolean(_identity)
keyword = _boolean(_keyword)
review = _boolean(_review)
closeout = _boolean(_closeout)
consumed = _boolean(_consumed)
snapshot = _boolean(_snapshot)
CHECKS = {fn.__name__: fn for fn in (identity, keyword, review, closeout, consumed, snapshot)}


def _unique_keys(pairs):
    data = {}
    for k, v in pairs:
        if k in data:
            raise ValueError("duplicate field")
        data[k] = v
    return data


def _finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("non-finite number")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=CHECKS)
    args = parser.parse_args()
    report = {"check": args.check, "metadata_ok": False}
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"), object_pairs_hook=_unique_keys,
                          parse_float=_finite, parse_constant=_finite)
        CHECKS[args.check].validate(**data)
    except Gap as issue:
        report.update(reason=issue.reason, field=issue.field)
        code = 1
    except (TypeError, ValueError, RecursionError):
        report.update(error="invalid input")
        code = 2
    else:
        report["metadata_ok"] = True
        code = 0
    print(json.dumps(report))
    return code


if __name__ == "__main__":
    sys.exit(main())
