"""RFC 0010 predecessor, coordination evidence and negative mapping checks."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF7.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"

# Pinned predecessor ad77faab6ef9dbdf9371be9b9da8508ea129883a.
PREVIOUS_OUTCOMES = "64a7e0f8"
PREVIOUS_ASSESSMENTS = ("54945074","ce785183","5f7a4b0f","88ea06dd","47f57310","e95b0b86","2fedbd2e")


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


class SharedConcurrencyLiteracyTests(unittest.TestCase):
    def test_predecessor_and_new_required_evidence(self):
        source = COURSE.read_text(encoding="utf-8")
        learning = source.split("\n## Learning outcomes\n", 1)[1].split(
            "\n## Modules\n", 1
        )[0].rstrip()
        self.assertEqual(checksum(learning.split("- **SEF7-O16:**", 1)[0].rstrip()),
                         PREVIOUS_OUTCOMES)
        module = source.split("### Module 4 — ", 1)[1].split("### Module 5 — ", 1)[0]
        self.assertIn("- SEF7-O16\n", module)
        self.assertEqual([int(n) for n in re.findall(r"(?m)^(\d+)\. ", module)],
                         list(range(1, 13)))
        completion = source.split("\n## Completion requirements\n", 1)[1].split(
            "### Completion decision", 1
        )[0]
        blocks = [m.group(0).rstrip() for m in re.finditer(
            r"(?m)^- \*\*SEF7-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+",
            completion,
        )]
        self.assertEqual(len(blocks), 7)
        self.assertTrue(blocks[3].startswith("- **SEF7-AS9**"))
        self.assertIn(", SEF7-O16\n", blocks[3])
        self.assertEqual(sum("SEF7-O16" in b for b in blocks), 1)
        for term in ("defined behavior", "two actual threads", "lost update",
                     "mutex", "two bounded input cases", "finite enclosing harness",
                     "wait-for cycle", "starvation schedule", "worker creation/join",
                     "finite tests do not prove"):
            self.assertIn(term, blocks[3])
        restored = blocks[3].replace(
            "SEF7-AS9** (required two-process pipes, eof and bounded coordination)",
            "SEF7-AS4** (required two-process pipes and eof)", 1,
        ).replace(", SEF7-O16\n", "\n", 1)
        blocks[3] = re.sub(r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
                           r"\1", restored)
        blocks[4] = blocks[4].replace(
            "SEF7-AS10** (required common network reasoning and blocking loopback tcp and framing)",
            "SEF7-AS5** (required blocking loopback tcp and framing)", 1,
        ).replace(", SEF7-O17\n", "\n", 1)
        blocks[4] = re.sub(
            r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
            r"\1", blocks[4],
        )
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS_ASSESSMENTS)
        self.assertIn("`SEF7-AS4` with `SEF7-AS9`", source)

    def test_missing_new_assessment_mapping_is_rejected(self):
        source = COURSE.read_text(encoding="utf-8")
        damaged = source.replace(", SEF7-O16\n", "\n", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF7.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECKER), "--course", str(target)],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF7-O16", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
