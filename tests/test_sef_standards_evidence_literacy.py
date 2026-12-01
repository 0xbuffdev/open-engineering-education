"""RFC 0017: standards interpretation and exact predecessor preservation."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF9.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Immediate predecessor: b4312efc878256eb28655daa07d2d26a23b0f4ab.
PREVIOUS_OUTCOMES = "e779dc8c"
PREVIOUS_BLOCKS = ("299adf9b", "32fcf386", "5b98f17f", "5731ce8b", "450a473a", "de6d4cb3", "af072c06", "5104362f")


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def require_standards_evidence(block):
    for phrase in (
        "source publisher, status/category, edition or revision",
        "relevant updates or errata",
        "binding project requirements",
        "source's stated interpretation conventions",
        "permitted alternative, non-applicable clause",
        "Expected results are independently derived before execution",
        "observed valid and violating results",
        "qualified limitation, correction or hold",
        "independent reviewer challenges one source interpretation",
        "source section, implementation version, project contract and actual test evidence",
    ):
        if phrase not in block:
            raise ValueError(phrase)


class StandardsEvidenceLiteracyTests(unittest.TestCase):
    def test_predecessors_and_required_evidence(self):
        source = COURSE.read_text(encoding="utf-8")
        learning = source.split("\n## Learning outcomes\n", 1)[1].split("\n## Modules\n", 1)[0]
        self.assertEqual(checksum(learning.split("- **SEF9-O28:**", 1)[0].rstrip()),
                         PREVIOUS_OUTCOMES)
        modules = source.split("\n## Modules\n", 1)[1].split("\n## Completion requirements\n", 1)[0]
        section = modules.split("### Module 6 — ", 1)[1].split("### Module 7 — ", 1)[0]
        self.assertIn("- SEF9-O28\n", section)
        self.assertLess(section.index("**Review standard and focused patch**"),
                        section.index("**Versioned specifications and source authority**"))
        self.assertLess(section.index("**Versioned specifications and source authority**"),
                        section.index("**Applicable requirements and bounded verification evidence**"))
        self.assertLess(section.index("**Applicable requirements and bounded verification evidence**"),
                        section.index("**Reproduce a substantive defect independently**"))
        self.assertIn("Versioned standards and evidence (\x60SEF9-O28\x60) | Module 6", source)
        blocks = [m.group(0).rstrip() for m in re.finditer(
            r"(?m)^- \*\*SEF9-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+", source
        )]
        self.assertEqual(len(blocks), 8)
        self.assertTrue(blocks[2].startswith("- **SEF9-AS16**"))
        self.assertEqual(sum("SEF9-O28" in b for b in blocks), 1)
        self.assertIn(", SEF9-O28\n", blocks[2])
        require_standards_evidence(blocks[2])
        for term in (
            "source publisher, status/category, edition or revision",
            "permitted alternative, non-applicable clause",
            "Expected results are independently derived before execution",
            "independent reviewer challenges one source interpretation",
        ):
            with self.subTest(term=term):
                with self.assertRaisesRegex(ValueError, re.escape(term)):
                    require_standards_evidence(blocks[2].replace(term, "removed"))
        self.assertIn("**Prerequisites:** [SEF5](SEF5.md)", source)
        # Undo only RFC 0017 additions and current successor references.
        blocks[2] = blocks[2].replace(
            "SEF9-AS16** (required focused peer code review, authorization, standards interpretation and regression repair)",
            "SEF9-AS10** (required focused peer code review, authorization and regression repair)", 1,
        ).replace(", SEF9-O28\n", "\n", 1)
        blocks[2] = re.sub(r"(?m) RFC 0017 addition: .+$", "", blocks[2])
        # Recover the RFC 0018 predecessor before older checksum comparisons.
        blocks[7] = re.sub(r"(?m) RFC 0018 addition: .+$", "", blocks[7])
        blocks[7] = blocks[7].replace("SEF9-AS17**", "SEF9-AS14**", 1).replace(", SEF9-O29\n", "\n", 1)
        blocks[7] = blocks[7].replace("SEF9-AS16,", "SEF9-AS10,", 1)
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS_BLOCKS)

    def test_missing_mapping_rejected(self):
        source = COURSE.read_text(encoding="utf-8")
        damaged = source.replace(", SEF9-O28\n  - Work:", "\n  - Work:", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF9.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECKER), "--course", str(target)],
                                    cwd=ROOT, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF9-O28", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
