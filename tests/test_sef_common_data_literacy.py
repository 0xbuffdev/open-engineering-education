"""RFC 0016: common data literacy and exact predecessor preservation."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF2.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"

# Immediate predecessor: 503a62d47a69cad803807e7ab3518c2cbd80f81b.
PREVIOUS_OUTCOMES = "1e71434b"
PREVIOUS_BLOCKS = ("c17994e7", "ffea0cc9", "a8d971a3", "3607837a", "f773344d", "7ec74164")


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def require_data_evidence(block):
    for phrase in (
        "stable identifiers", "allowed cardinality", "repeated display value",
        "nested representation", "identifier-linked representation",
        "invalid/missing reference", "parent-deletion cases",
        "rejected operations leave the valid input/state unchanged",
        "record association, in-process ownership and authorization",
        "unfamiliar small relation or deletion case",
        "invalid-operation preservation evidence",
    ):
        if phrase not in block:
            raise ValueError(phrase)


class CommonDataLiteracyTests(unittest.TestCase):
    def test_predecessors_and_required_evidence(self):
        source = COURSE.read_text(encoding="utf-8")
        learning = source.split("\n## Learning outcomes\n", 1)[1].split(
            "\n## Modules\n", 1
        )[0].strip()
        self.assertEqual(checksum(learning.split("- **SEF2-O15:**", 1)[0].rstrip()),
                         PREVIOUS_OUTCOMES)
        modules = source.split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        section = modules.split("### Module 9 — ", 1)[1].split("### Module 10 — ", 1)[0]
        self.assertIn("- SEF2-O15\n", section)
        self.assertLess(section.index("**Define the user's command contract**"),
                        section.index("**Entity identity and relationship representations**"))
        self.assertLess(section.index("**Entity identity and relationship representations**"),
                        section.index("**Relationship integrity and invalid operations**"))
        self.assertLess(section.index("**Relationship integrity and invalid operations**"),
                        section.index("**Separate CLI, domain and persistence responsibilities**"))
        blocks = [m.group(0).rstrip() for m in re.finditer(
            r"(?m)^- \*\*SEF2-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+", source
        )]
        self.assertEqual(len(blocks), 6)
        self.assertTrue(blocks[4].startswith("- **SEF2-AS9**"))
        self.assertEqual(sum("SEF2-O15" in b for b in blocks), 1)
        self.assertIn(", SEF2-O15\n", blocks[4])
        require_data_evidence(blocks[4])
        for phrase in ("allowed cardinality", "invalid/missing reference",
                       "rejected operations leave the valid input/state unchanged"):
            with self.subTest(phrase=phrase):
                with self.assertRaisesRegex(ValueError, re.escape(phrase)):
                    require_data_evidence(blocks[4].replace(phrase, "removed"))
        blocks[4] = re.sub(r"(?m) RFC 0016 addition: .+$", "", blocks[4]).replace(
            "SEF2-AS9** (required persistent command-line application and bounded data modeling)",
            "SEF2-AS5** (required persistent command-line application)", 1,
        ).replace(", SEF2-O15\n", "\n", 1)
        blocks[5] = blocks[5].replace("existing SEF2-AS9 task manager",
                                     "existing SEF2-AS5 task manager", 1).replace(
            "persistence from AS9 remain correct", "persistence from AS5 remain correct", 1
        )
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS_BLOCKS)
        self.assertIn("**Prerequisites:** [SEF1](SEF1.md)", source)

    def test_missing_outcome_mapping_is_rejected(self):
        source = COURSE.read_text(encoding="utf-8")
        damaged = source.replace(", SEF2-O15\n  - Work:", "\n  - Work:", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF2.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECKER), "--course", str(target)],
                                    cwd=ROOT, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF2-O15", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
