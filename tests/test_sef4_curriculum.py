"""Regression tests for SEF4's outcome-driven algorithms course."""

from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF4.md"
CATALOG = ROOT / "curriculum" / "SEF" / "README.md"


class SEF4CurriculumTests(unittest.TestCase):
    def test_strict_outcome_validator_accepts_sef4(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/check-outcome-curriculum.py"),
             "--course", str(COURSE)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)

    def test_program_validator_accepts_current_sef_catalog(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/check-sef-curriculum.py")],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
        current = sum(
            "**Specification:** `v0.2.0`" in course.read_text(encoding="utf-8")
            for course in COURSE.parent.glob("SEF[0-9]*.md")
        )
        self.assertEqual(current, 11)
        self.assertIn("(OEE v0.2.0)", result.stdout)

    def test_all_fifteen_outcomes_have_required_assessments(self):
        course = COURSE.read_text(encoding="utf-8")
        learning = course.split("\n## Learning outcomes\n", 1)[1].split(
            "\n## Modules\n", 1
        )[0]
        outcomes = set(re.findall(r"(?m)^- \*\*(SEF4-O\d+):\*\*", learning))
        self.assertEqual(outcomes, {f"SEF4-O{i}" for i in range(1, 16)})
        completion = course.split("\n## Completion requirements\n", 1)[1]
        blocks = re.split(
            r"(?=^- \*\*SEF4-AS\d+\*\* \(required )",
            completion, flags=re.M,
        )[1:]
        self.assertEqual(len(blocks), 7)
        covered = set()
        for number, block in zip((1, 2, 3, 4, 5, 8, 7), blocks):
            self.assertTrue(block.startswith(f"- **SEF4-AS{number}**"))
            for field in ("Outcomes", "Work", "Criteria", "Evidence"):
                self.assertRegex(block, rf"(?m)^  - {field}: \S")
            reference = re.search(r"(?m)^  - Outcomes: (.+)$", block)
            self.assertIsNotNone(reference)
            covered.update(re.findall(r"SEF4-O\d+", reference.group(1)))
        self.assertEqual(covered, outcomes)

    def test_modules_follow_stable_outcomes_without_a_fixed_count(self):
        course = COURSE.read_text(encoding="utf-8")
        modules = course.split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        matches = list(re.finditer(r"(?m)^### Module (\d+) — ", modules))
        self.assertTrue(matches)
        self.assertEqual(
            [int(match.group(1)) for match in matches],
            list(range(1, len(matches) + 1)),
        )
        assigned = set()
        for i, module in enumerate(matches):
            next_start = matches[i + 1].start() if i + 1 < len(matches) else len(modules)
            block = modules[module.start():next_start]
            self.assertEqual(block.count("#### Outcomes"), 1)
            self.assertEqual(block.count("#### Lessons"), 1)
            refs, lessons = block.split("#### Lessons", 1)
            outcome_ids = re.findall(r"(?m)^- (SEF4-O\d+)$", refs)
            self.assertTrue(outcome_ids)
            self.assertEqual(len(outcome_ids), len(set(outcome_ids)))
            assigned.update(outcome_ids)
            numbers = [int(x) for x in re.findall(r"(?m)^(\d+)\. ", lessons)]
            self.assertEqual(numbers, list(range(1, len(numbers) + 1)))
            self.assertTrue(numbers)
        self.assertEqual(assigned, {f"SEF4-O{i}" for i in range(1, 16)})

    def test_status_and_program_authority_preserved(self):
        text = COURSE.read_text(encoding="utf-8")
        self.assertIn("**Prerequisites:** [SEF11](SEF11.md)", text)
        self.assertIn("**Duration:** 12–14 weeks", text)
        self.assertIn("**Status:** `draft`", text)
        self.assertIn("**Specification:** `v0.2.0`", text)
        self.assertNotIn("— `test`", text)
        self.assertNotIn("— `lab`", text)
        self.assertNotIn("Final integration lab — required", text)
        catalog = CATALOG.read_text(encoding="utf-8")
        self.assertIn("[SEF4](SEF4.md)", catalog)
        self.assertIn("| 12–14 weeks | SEF11 |", catalog)
        self.assertIn("All eleven SEF course files use", catalog)
        self.assertIn("OEE `v0.2.0` outcome and summative assessment contracts", catalog)


if __name__ == "__main__":
    unittest.main()
