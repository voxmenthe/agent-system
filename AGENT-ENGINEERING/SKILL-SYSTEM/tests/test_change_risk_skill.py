"""change-risk skill contract, registry record, provenance, and guide entry; no model calls."""
from __future__ import annotations

import json
from pathlib import Path
import unittest

from skill_system.model import validate_skill_tree

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skills" / "change-risk"
REFERENCE_REVISION = "8792394ff1b655e0af451b8fabb68ef0cfcbd208"


class ChangeRiskSkillTests(unittest.TestCase):
    def setUp(self) -> None:
        self.skill = (SKILL_ROOT / "SKILL.md").read_text()
        self.record = json.loads((ROOT / "registry.json").read_text())["skills"]["change-risk"]

    def test_validates_and_is_explicit_only_read_only(self) -> None:
        self.assertRegex(validate_skill_tree(SKILL_ROOT, "change-risk"), r"^sha256:")
        metadata = (SKILL_ROOT / "agents/openai.yaml").read_text()
        self.assertIn("disable-model-invocation: true", self.skill)
        self.assertIn("allow_implicit_invocation: false", metadata)
        self.assertEqual("custom", self.record["ownership"])
        self.assertEqual("skills/change-risk", self.record["source"])
        self.assertEqual("read-only", self.record["effect_ceiling"])
        self.assertEqual(["~/.agents/skills/change-risk"], self.record["install_targets"])
        self.assertEqual(REFERENCE_REVISION, self.record["provenance"]["reference_revision"])

    def test_notice_and_license_credit_both_upstreams(self) -> None:
        notice = (SKILL_ROOT / "NOTICE.md").read_text()
        license_text = (SKILL_ROOT / "LICENSE").read_text()
        self.assertIn(REFERENCE_REVISION, notice)
        self.assertIn("https://github.com/warpdotdev/common-skills", notice)
        self.assertTrue(license_text.startswith("MIT License"))
        self.assertIn("Copyright (c) 2026 Denver Technologies, Inc.", license_text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", license_text)

    def test_source_rubric_is_preserved(self) -> None:
        for category in (
            "**Alignment (poor ⚠️ / decent 👀 / good ✅):**",
            "**Impact (large ⚠️ / medium 👀 / small ✅):**",
            "**Verification (poor ⚠️ / decent 👀 / good ✅):**",
            "**Rollback cost (high ⚠️ / medium 👀 / low ✅):**",
            "**Error detection (poor ⚠️ / decent 👀 / good ✅ / N/A ✅):**",
        ):
            self.assertIn(category, self.skill)
        for rule in (
            "- ⚠️ = 3\n- 👀 = 2\n- ✅ = 1",
            "- Impact = 2x\n- Verification = 2x\n- Rollback cost = 1.5x\n"
            "- Error detection = 1x\n- Alignment = 1x",
            "- low: < 1.5\n- medium: 1.5 – < 2.25\n- high: ≥ 2.25",
            "Keep the numerical score and its calculations internal",
        ):
            self.assertIn(rule, self.skill)

    def test_commits_by_default_and_intent_over_pr_text(self) -> None:
        self.assertIn("`@{upstream}..HEAD`", self.skill)
        self.assertIn("rate `HEAD`", self.skill)
        sources = [
            "1. What the user says when invoking the skill",
            "2. For a change from an earlier session",
            "3. Commit messages, PR descriptions, and linked issues",
        ]
        positions = [self.skill.index(source) for source in sources]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("A missing description or\n   issue is not a gap.", self.skill)
        self.assertIn("Intent: <the intent rated against", self.skill)

    def test_user_guide_carries_the_explicit_boundary(self) -> None:
        guide = (ROOT / "USER-GUIDE.md").read_text()
        self.assertIn("[`change-risk`](skills/change-risk/SKILL.md)", guide)
        self.assertIn("`$change-risk`", guide)


if __name__ == "__main__":
    unittest.main()
