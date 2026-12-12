"""Review existing metadata only. Reads one JSON object from stdin, writes no files."""
import argparse
from datetime import datetime
import json
from pathlib import PurePosixPath, PureWindowsPath
import re
import sys


def _label(value):
    if not isinstance(value, str):
        return False
    value = value.strip()
    return (value.casefold() not in {"", "none", "null", "unknown", "n/a", "待确认", "未知", "待核验", "-"}
            and not value.startswith(("<", "{", "〔待确认")))


def _count(value):
    return type(value) is int and value >= 0


def identity(registered, current):
    """Exact case/path, no contradictions, plus an acquisition identifier or existing digest."""
    for key in ("case_key", "path"):
        if not _label(registered.get(key)) or registered[key] != current.get(key):
            return False
    if not any(cls(current["path"]).is_absolute() for cls in (PureWindowsPath, PurePosixPath)):
        return False
    confirmed = False
    for key in ("size", "version", "acquisition_id", "md5", "sha1", "sha256"):
        a, b = registered.get(key), current.get(key)
        if a is None or b is None:
            continue
        if key == "size":
            if not _count(a) or not _count(b) or a != b:
                return False
        elif key in ("acquisition_id", "version"):
            if not _label(a) or a != b:
                return False
            confirmed |= key == "acquisition_id"
        else:
            width = {"md5": 32, "sha1": 40, "sha256": 64}[key]
            if not (_label(a) and _label(b) and a != "0" * width and re.fullmatch(r"[a-fA-F0-9]{%d}" % width, a)
                    and a.casefold() == b.casefold()):
                return False
            confirmed = True
    return confirmed


def keyword(expected, scopes):
    """Can a zero-hit statement describe every declared keyword search scope?"""
    if not isinstance(expected, list) or not expected or not all(map(_label, expected)):
        return False
    if not isinstance(scopes, dict) or len(expected) != len(set(expected)) or set(expected) != set(scopes):
        return False
    for row in scopes.values():
        if not isinstance(row, dict):
            return False
        if any(not _count(row.get(k)) or row[k] != 0 for k in ("exit_code", "total")):
            return False
        if "returned" in row and (not _count(row["returned"]) or row["returned"] != 0):
            return False
        if (row.get("source_complete") is not True or row.get("next_offset", False) is not None
                or row.get("index_state") != "current" or row.get("index_coverage") != "covered"
                or row.get("error") or row.get("truncation_reason") or row.get("matches")):
            return False
    return True


def review(revision, review):
    """A completed, attributable, independent review tied to the published answer revision."""
    if not _count(revision) or not _count(review.get("source_revision")) or review["source_revision"] != revision:
        return False
    if not all(_label(review.get(k)) for k in ("analyst", "reviewer", "method", "reviewed_at")):
        return False
    if review["analyst"].strip().casefold() == review["reviewer"].strip().casefold():
        return False
    try:
        stamp = datetime.fromisoformat(review["reviewed_at"].replace("Z", "+00:00"))
    except ValueError:
        return False
    refs = review.get("evidence_paths")
    return (stamp.tzinfo is not None and review.get("result") == "passed"
            and isinstance(refs, list) and bool(refs) and all(map(_label, refs)))


def closeout(state):
    """The publisher has finished a normal phase. User stops and timeouts freeze separately."""
    keys = ("pending_dispatch", "in_progress", "pending_review")
    return (state.get("stop_reason", False) is None
            and all(_count(state.get(k)) and state[k] == 0 for k in keys)
            and _count(state.get("revision")) and _count(state.get("final_revision"))
            and state["final_revision"] == state["revision"])


def consumed(state, acknowledgements):
    """Delivery and remote readback remain separate checks."""
    consumers = state.get("consumers")
    if not (closeout(state) and state.get("analysis_complete") is True and isinstance(consumers, list)
            and all(map(_label, consumers)) and len(set(consumers)) == len(consumers)
            and isinstance(acknowledgements, dict)):
        return False
    return all(_count(acknowledgements.get(k)) and acknowledgements[k] == state["final_revision"]
               for k in consumers)


CHECKS = {fn.__name__: fn for fn in (identity, keyword, review, closeout, consumed)}


def _unique_keys(pairs):
    data = {}
    for k, v in pairs:
        if k in data:
            raise ValueError("duplicate field")
        data[k] = v
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=CHECKS)
    args = parser.parse_args()
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"), object_pairs_hook=_unique_keys)
        ok = CHECKS[args.check](**data)
    except (AttributeError, KeyError, TypeError, ValueError):
        print(json.dumps({"check": args.check, "metadata_ok": False, "error": "invalid input"}))
        return 2
    print(json.dumps({"check": args.check, "metadata_ok": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
