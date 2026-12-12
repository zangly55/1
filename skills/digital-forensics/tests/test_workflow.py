"""Release smoke tests for the unified entry and its documented handoff examples."""
import json
from pathlib import Path
import re
import unittest

from test_review_checks import checks

BASE = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8-sig")


def linked(root, filename, suffix):
    targets = re.findall(r"\]\(([^)\n#]+)(?:#[^)]*)?\)", read(root / filename))
    paths = {(root / path).resolve() for path in targets if path.endswith(suffix)}
    if len(paths) != 1:
        raise AssertionError(f"Expected one target for {suffix}")
    target = paths.pop()
    if (BASE / "modules").is_dir() and not target.is_relative_to(BASE):
        raise AssertionError("Bundled guides must use links within the skill")
    return target


def json_blocks(text):
    return [json.loads(match[2]) for match in re.finditer(r"(?ms)^(```|~~~)json\n(.*?)^\1", text)]


class Workflow(unittest.TestCase):
    def test_documented_examples_run(self):
        guide = BASE / "references/review-checks.md"
        self.assertEqual(linked(BASE, "SKILL.md", "references/review-checks.md"), guide)
        keyword, snapshot = json_blocks(read(guide))
        self.assertTrue(checks.keyword(**keyword))
        self.assertTrue(checks.snapshot(**snapshot))
        snapshot["state"]["all_questions_resolved"] = True
        self.assertFalse(checks.snapshot(**snapshot))

    def test_public_and_installed_team_entry(self):
        skill = read(BASE / "SKILL.md")
        team = linked(BASE, "SKILL.md", "didctf-8p-team-solver/SKILL.md")
        module = read(team)
        self.assertIn("明确要求八人", skill)
        self.assertIn("仅明确要求八人", module)
        self.assertIn("核对任务只给问题与依据", skill)
        self.assertNotIn("GPT 八个独立子代理（必需）", module)
        self.assertNotIn("默认八人", skill)
        self.assertIn("snapshot", skill)
        self.assertIn("单题", skill)

    def test_template_is_not_a_completed_handoff(self):
        team = linked(BASE, "SKILL.md", "didctf-8p-team-solver/SKILL.md").parent
        template = read(team / "references/templates.md")
        self.assertEqual(linked(team / "references", "templates.md", "references/review-checks.md"),
                         BASE / "references/review-checks.md")
        state, = (row for row in json_blocks(template) if "verified" in row and "analysis_complete" in row)
        for key in ("pending_dispatch", "in_progress", "pending_review", "final_revision"):
            self.assertIsNone(state[key])
        self.assertIs(state["analysis_complete"], False)
        self.assertEqual(state["consumers"], [])
        self.assertFalse(checks.closeout(state))
        self.assertFalse(checks.consumed(state, {}))
        self.assertNotIn('verified_by="GPT"', template)
        self.assertIn("snapshot", template)


if __name__ == "__main__":
    unittest.main()
