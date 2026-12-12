"""Synthetic regressions. No case files, product processes or services are needed."""
import importlib.util
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("review_checks", Path(__file__).resolve().parents[1] / "scripts/review_checks.py")
checks = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checks)


class ReviewTests(unittest.TestCase):
    def test_same_path_only(self):
        base = dict(case_key="demo", path="/demo/record", size=42)
        self.assertFalse(checks.identity(base, base))
        for marker in ("", None, "unknown", "待确认", "<采集标识>"):
            self.assertFalse(checks.identity(dict(base, acquisition_id=marker), dict(base, acquisition_id=marker)))

    def test_changed_evidence(self):
        ref = dict(case_key="demo", path="/demo/record", size=42, acquisition_id="sample-A", version="v1")
        self.assertTrue(checks.identity(ref, ref))
        relative = dict(ref, path="demos/record")
        self.assertFalse(checks.identity(relative, relative))
        for change in (dict(size=41), dict(path="/demo/other"), dict(case_key="B"), dict(version="v2"),
                       dict(acquisition_id="sample-B"), dict(acquisition_id=None)):
            self.assertFalse(checks.identity(ref, {**ref, **change}))

    def test_digest(self):
        a = dict(case_key="C", path="/demo/file", sha256="a"*64)
        self.assertTrue(checks.identity(a, dict(a, sha256="A"*64)))
        self.assertFalse(checks.identity(a, dict(a, sha256="b"*64)))
        self.assertFalse(checks.identity(dict(a, sha256="0"*64), dict(a, sha256="0"*64)))
        self.assertFalse(checks.identity(dict(a, sha256="xyz"), dict(a, sha256="xyz")))

    def test_keyword_coverage(self):
        ok = dict(exit_code=0, next_offset=None, source_complete=True, total=0, index_state="current", index_coverage="covered")
        self.assertTrue(checks.keyword(["A", "B"], {"A":ok, "B":ok}))
        self.assertFalse(checks.keyword([], {}))
        self.assertFalse(checks.keyword(["A", "B"], {"A":ok}))
        for field in ok:
            self.assertFalse(checks.keyword(["A"], {"A":{k:v for k,v in ok.items() if k!=field}}))
        for change in (dict(index_state="stale"), dict(index_coverage="partial"), dict(source_complete=False),
                       dict(returned=1), dict(total=1), dict(total=False), dict(exit_code=1), dict(next_offset=10),
                       dict(error="timeout"), dict(truncation_reason="limit")):
            self.assertFalse(checks.keyword(["A","B"], {"A":ok,"B":{**ok,**change}}))

    def test_independent_review(self):
        ok = dict(analyst="A", reviewer="B", method="source comparison", reviewed_at="2026-12-12T09:00:00+08:00",
                  source_revision=2, result="passed", evidence_paths=["demo:L2"])
        self.assertTrue(checks.review(2, ok))
        self.assertFalse(checks.review(3, ok))
        for change in (dict(reviewer="A"), dict(reviewer=" A "), dict(result="pending"), dict(method=""),
                       dict(reviewed_at="yesterday"), dict(evidence_paths=[]), dict(evidence_paths=[""])):
            self.assertFalse(checks.review(2, {**ok,**change}))

    def test_batch_end_is_not_phase_end(self):
        ready = dict(pending_dispatch=0, in_progress=0, pending_review=0, final_revision=3, revision=3, stop_reason=None)
        self.assertTrue(checks.closeout(ready))
        for change in (dict(pending_dispatch=1), dict(pending_review=1), dict(in_progress=1),
                       dict(stop_reason="user_stop"), dict(stop_reason="deadline"), dict(revision=4), dict(pending_review=None)):
            self.assertFalse(checks.closeout({**ready,**change}))
        self.assertFalse(checks.closeout({}))

    def test_consumer_acknowledgement(self):
        ok = dict(analysis_complete=True, pending_dispatch=0, in_progress=0, pending_review=0,
                  revision=2, final_revision=2, stop_reason=None, consumers=["archive"])
        self.assertTrue(checks.consumed(ok, {"archive":2}))
        self.assertFalse(checks.consumed(ok, {"archive":1}))
        self.assertFalse(checks.consumed(ok, {}))
        self.assertFalse(checks.consumed(dict(ok, analysis_complete=False), {"archive":2}))


if __name__ == "__main__":
    unittest.main()
