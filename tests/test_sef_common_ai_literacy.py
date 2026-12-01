"""RFC 0014: common AI literacy and predecessor preservation."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF9.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Pinned immediate predecessor 762addde418e439f26f60640a263dad7f350c28c.
PREVIOUS_OUTCOMES = "08a6b783"
PREVIOUS_BLOCKS = ("299adf9b", "32fcf386", "5b98f17f", "c6cdc83c", "450a473a", "de6d4cb3", "af072c06", "eaa46062")


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def validate_literacy(block):
    for term in (
        "documented fitting provenance", "independent expected labels",
        "actually execute", "normal and changed", "classical AI goal/constraint search",
        "same authentic assistant proposal", "one independently checked claim",
        "never runtime inference", "does not establish broader accuracy",
        "accountable human owner", "fallback or stop condition", "No training",
    ):
        if term not in block:
            raise ValueError(term)


class CommonAILiteracyTests(unittest.TestCase):
    def test_predecessors_and_new_evidence(self):
        source = COURSE.read_text(encoding="utf-8")
        learning = source.split("\n## Learning outcomes\n", 1)[1].split("\n## Modules\n", 1)[0]
        self.assertEqual(checksum(learning.split("- **SEF9-O27:**", 1)[0].rstrip()), PREVIOUS_OUTCOMES)
        modules = source.split("\n## Modules\n", 1)[1].split("\n## Completion requirements\n", 1)[0]
        section = re.search(r"(?ms)^### Module 7 — .*?(?=^### Module |\Z)", modules).group(0)
        self.assertIn("- SEF9-O27\n", section)
        self.assertLess(section.index("**Mechanisms and task boundaries**"),
                        section.index("**What a coding assistant can and cannot establish**"))
        self.assertIn("**Prerequisites:** [SEF5](SEF5.md)", source)
        completion = source.split("\n## Completion requirements\n", 1)[1].split("### Completion decision", 1)[0]
        blocks = [m.group(0).rstrip() for m in re.finditer(
            r"(?m)^- \*\*SEF9-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+", completion)]
        self.assertEqual(len(blocks), 8)
        self.assertTrue(blocks[3].startswith("- **SEF9-AS15**"))
        self.assertEqual(sum("SEF9-O27" in b for b in blocks), 1)
        self.assertIn(", SEF9-O27\n", blocks[3])
        validate_literacy(blocks[3])
        for term in ("documented fitting provenance", "independent expected labels",
                     "same authentic assistant proposal", "accountable human owner"):
            with self.subTest(term=term):
                with self.assertRaisesRegex(ValueError, term):
                    validate_literacy(blocks[3].replace(term, "removed"))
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
        blocks[3] = blocks[3].replace(
            "SEF9-AS15** (required common AI literacy, constrained assistant proposal and human verification)",
            "SEF9-AS4** (required constrained assistant proposal and human verification)", 1,
        ).replace(", SEF9-O27\n", "\n", 1)
        blocks[3] = re.sub(r"(?m) RFC 0014 addition: .+$", "", blocks[3])
        blocks[7] = blocks[7].replace("SEF9-AS15, SEF9-AS5–SEF9-AS6", "SEF9-AS4–SEF9-AS6", 1)
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS_BLOCKS)

    def test_missing_mapping_rejected(self):
        source = COURSE.read_text(encoding="utf-8")
        damaged = source.replace(", SEF9-O27\n", "\n", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF9.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECKER), "--course", str(target)],
                cwd=ROOT, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF9-O27", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
