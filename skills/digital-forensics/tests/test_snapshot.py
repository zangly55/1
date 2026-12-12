"""Regression cases for contradictory metadata and final handoffs. Only synthetic data."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from test_review_checks import checks


def review():
    return dict(analyst="A", reviewer="B", method="compare source records",
                reviewed_at="2026-12-12T09:20:00+08:00", result="passed",
                source_revision=2, evidence_paths=["demo:L2"])


def batch():
    answers = [
        dict(question_id="Q1", status="solved", revision=2, answer_file="answer/Q1.json",
             evidence_paths=["demo:L1"], review=review()),
        dict(question_id="Q2", status="needs_review", revision=1),
        dict(question_id="Q3", status="unsolved", revision=0),
        dict(question_id="Q4", status="skipped", revision=1, skip_reason="excluded by request"),
    ]
    state = dict(revision=5, final_revision=5, stop_reason=None, analysis_complete=True,
                 pending_dispatch=0, in_progress=0, pending_review=0, all_questions_resolved=False,
                 verified=[dict(question_id="Q1", revision=2, review=review(), verified_by="B")],
                 needs_review=["Q2"], skipped_ids=["Q4"], consumers=["writer"])
    return dict(expected=["Q1", "Q2", "Q3", "Q4"], answers=answers, state=state)


class Contradictions(unittest.TestCase):
    def test_binding_conflicts(self):
        base = dict(case_key="demo", path="/demo/sample", eid=1, parse_batch="B",
                    case_number="C", cid=2, acquisition_id="source-01")
        self.assertTrue(checks.identity(base, base))
        for edit in (dict(eid=2), dict(eid=True), dict(cid="2"), dict(parse_batch=None),
                     dict(parse_batch="A"), dict(case_number="D"), dict(batch_confirmed=False),
                     dict(parse_complete=False), dict(time_conflict=True), dict(sample_replaced=True),
                     dict(reacquired=True)):
            with self.subTest(edit=edit):
                self.assertFalse(checks.identity(base, {**base, **edit}))
                self.assertFalse(checks.identity({**base, **edit}, base))
        for key in ("eid", "parse_batch"):
            self.assertFalse(checks.identity(base, {k: v for k, v in base.items() if k != key}))

    def test_binding_label_cannot_double_as_acquisition_id(self):
        base = dict(case_key="demo", path=r"C:\samples\record.bin", eid=3, parse_batch="batch-B")
        for marker in (base["path"], "record.bin", "RECORD.BIN", "demo", "3", "batch-B", "待核实"):
            item = dict(base, acquisition_id=marker)
            self.assertFalse(checks.identity(item, item))
        item = dict(base, acquisition_id="record.bin", sha256="a" * 64)
        self.assertTrue(checks.identity(item, item))

    def test_zero_hits_cannot_override_failed_query(self):
        ok = dict(exit_code=0, next_offset=None, source_complete=True, total=0, matches=[],
                  index_state="current", index_coverage="covered", status="success")
        self.assertTrue(checks.keyword(["A"], {"A": ok}))
        for edit in (dict(matches={}), dict(matches=None), dict(matches=""), dict(truncated=True),
                     dict(failed_pages=1), dict(skipped_pages=1), dict(status="failed"),
                     dict(status=None), dict(error=[]), dict(truncation_reason={}), dict(timed_out=True),
                     dict(success=False), dict(has_more=True), dict(question_scope_complete=False)):
            with self.subTest(edit=edit):
                self.assertFalse(checks.keyword(["A"], {"A": {**ok, **edit}}))

    def test_scope_and_filter_binding(self):
        ok = dict(exit_code=0, next_offset=None, source_complete=True, total=0, filter_id="F1",
                  index_state="current", index_coverage="covered")
        scopes = {"A": dict(ok, scope_id="A"), "B": dict(ok, scope_id="B")}
        self.assertTrue(checks.keyword(["A", "B"], scopes))
        for edit in (dict(scope_id="A"), dict(filter_id="F2"), dict(filter_id=None)):
            self.assertFalse(checks.keyword(["A", "B"], {**scopes, "B": {**scopes["B"], **edit}}))
        del scopes["A"]["filter_id"]
        self.assertFalse(checks.keyword(["A", "B"], scopes))

    def test_review_identity_and_time(self):
        self.assertTrue(checks.review(2, dict(review(), reviewed_at="2026-12-12T01:20:00Z")))
        for edit in (dict(reviewer="Ａ"), dict(reviewer="A\u200b"), dict(method="未复核"),
                     dict(analyst_id="a", reviewer_id="A"), dict(reviewer_id="B"),
                     dict(reviewed_at="2026-12-12X11:08:00+08:00"), dict(evidence_paths=["***"]),
                     dict(reviewed_at="2026-02-30T11:08+08:00"), dict(reviewed_at="2026-12-12T11:08:00+08:61")):
            with self.subTest(edit=edit):
                self.assertFalse(checks.review(2, {**review(), **edit}))

    def test_no_phantom_receipts(self):
        state = batch()["state"]
        self.assertTrue(checks.consumed(state, {"writer": 5}))
        self.assertTrue(checks.consumed(dict(state, consumers=[]), {}))
        self.assertFalse(checks.consumed(dict(state, consumers=[]), {"writer": 5}))
        self.assertFalse(checks.consumed(state, {"writer": 5, "other": 5}))
        for edit in (dict(revision=0, final_revision=0), dict(pending_members=["A"]),
                     dict(unconfirmed_stops=["A"])):
            self.assertFalse(checks.closeout({**state, **edit}))


class Snapshot(unittest.TestCase):
    def test_phase_can_finish_with_open_questions(self):
        data = batch()
        self.assertTrue(checks.snapshot(**data))
        data["answers"].reverse()
        self.assertTrue(checks.snapshot(**data))
        data["state"]["all_questions_resolved"] = True
        self.assertFalse(checks.snapshot(**data))

    def test_partial_or_interrupted(self):
        for edit in (dict(analysis_complete=False), dict(final_revision=4), dict(stop_reason="timeout"),
                     dict(pending_review=1), dict(verified=[]), dict(needs_review=[]),
                     dict(skipped_ids=["Q4", "Q4"]), dict(unsolved_ids=["Q1"])):
            data = batch()
            data["state"].update(edit)
            self.assertFalse(checks.snapshot(**data))
        data = batch()
        data["answers"].pop(2)
        self.assertFalse(checks.snapshot(**data))

    def test_duplicate_or_unknown_id(self):
        for replacement in ("Q2", "Ｑ２", "Q5", " Q1 ", None):
            data = batch()
            data["answers"][0]["question_id"] = replacement
            self.assertFalse(checks.snapshot(**data))
        data = batch()
        data["state"]["verified"] *= 2
        self.assertFalse(checks.snapshot(**data))
        data = batch()
        data["expected"].append("Q4")
        self.assertFalse(checks.snapshot(**data))

    def test_not_verified_after_withdrawal(self):
        data = batch()
        data["answers"][0]["status"] = "needs_review"
        data["state"]["needs_review"].append("Q1")
        self.assertFalse(checks.snapshot(**data))
        data["state"]["verified"].clear()
        self.assertTrue(checks.snapshot(**data))

    def test_stale_or_substituted_record(self):
        for edit in (dict(revision=5), dict(status="candidate"), dict(verified_by="C"),
                     dict(review=dict(review(), evidence_paths=["demo:L99"])), dict(case_key="other"),
                     dict(answer_file="answer/Q3.json"), dict(evidence_paths=["demo:L10"])):
            data = batch()
            data["state"]["verified"][0].update(edit)
            self.assertFalse(checks.snapshot(**data))
        for edit in (dict(source_revision=1), dict(reviewer="A"), dict(question_id="Q3"),
                     dict(answer_file="answer/Q3.json"), dict(result="pending")):
            data = batch()
            for row in (data["answers"][0], data["state"]["verified"][0]):
                row["review"].update(edit)
            self.assertFalse(checks.snapshot(**data))

    def test_cross_case_and_status_counts(self):
        data = batch()
        state = data["state"]
        state.update(case_key="demo", counts=dict(solved=1, needs_review=1, unsolved=1, skipped=1))
        for row in data["answers"]:
            row["case_key"] = "demo"
        self.assertTrue(checks.snapshot(**data))
        for count in (0, True, -1):
            state["counts"]["solved"] = count
            self.assertFalse(checks.snapshot(**data))
        del state["counts"]
        data["answers"][2]["case_key"] = "elsewhere"
        self.assertFalse(checks.snapshot(**data))

    def test_exclusions_are_not_successes(self):
        data = batch()
        state = data["state"]
        data["expected"] = ["Q1", "Q4"]
        data["answers"] = [data["answers"][0], data["answers"][3]]
        state.update(needs_review=[], all_questions_resolved=True)
        self.assertTrue(checks.snapshot(**data))
        data["answers"].pop(0)
        data["expected"].pop(0)
        state["verified"].clear()
        self.assertFalse(checks.snapshot(**data))
        state["all_questions_resolved"] = False
        self.assertTrue(checks.snapshot(**data))
        del data["answers"][0]["skip_reason"]
        self.assertFalse(checks.snapshot(**data))

    def test_different_questions_cannot_share_one_formal_file(self):
        data = batch()
        data["answers"][1] = dict(copy.deepcopy(data["answers"][0]), question_id="Q2")
        state = data["state"]
        state["needs_review"].clear()
        state["verified"].append(dict(copy.deepcopy(state["verified"][0]), question_id="Q2"))
        self.assertFalse(checks.snapshot(**data))
        data["answers"][1]["answer_file"] = "answer/Q2.json"
        self.assertTrue(checks.snapshot(**data))


class CommandLine(unittest.TestCase):
    def invoke(self, raw, code, name="snapshot"):
        result = subprocess.run([sys.executable, "-B", str(Path(checks.__file__)), name],
                                input=raw, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertEqual(result.stderr, b"")
        out = json.loads(result.stdout)
        self.assertEqual(out["check"], name)
        self.assertIs(out["metadata_ok"], code == 0)
        self.assertNotIn(b"PRIVATE", result.stdout)
        return out

    def test_success_and_safe_diagnostics(self):
        data = batch()
        self.invoke(json.dumps(data).encode("utf-8-sig"), 0)
        data["answers"][0]["review"]["method"] = "PRIVATE"
        out = self.invoke(json.dumps(data).encode(), 1)
        self.assertEqual(out["field"], "state.verified[0].review")
        self.assertEqual(out["reason"], "review_mismatch")
        data = batch()
        data["state"]["verified"][0]["verified_by"] = "PRIVATE"
        out = self.invoke(json.dumps(data).encode(), 1)
        self.assertEqual(out["field"], "state.verified[0].verified_by")
        self.assertEqual(out["reason"], "reviewer_mismatch")
        out = self.invoke(b'{"expected":["PRIVATE"],"scopes":{"PRIVATE":{"exit_code":2}}}', 1, "keyword")
        self.assertEqual(out["field"], "scopes[0].exit_code")

    def test_invalid_input_is_not_a_gap(self):
        for raw in (b"{", b"[]", b"\xff", b'{"PRIVATE":0,"PRIVATE":1}', b'{"state":{"x":NaN}}',
                    b'{"state":{"x":Infinity}}', b'{"state":{"x":1e999}}', b'{"PRIVATE":null}'):
            self.assertEqual(self.invoke(raw, 2, "closeout")["error"], "invalid input")
        self.invoke(b'{"revision":1,"review":{},"loc":"PRIVATE"}', 2, "review")


if __name__ == "__main__":
    unittest.main()
