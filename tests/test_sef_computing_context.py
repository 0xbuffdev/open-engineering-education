"""RFC 0015: preserve SEF1 technical obligations and contextual evidence."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF1.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Pinned immediate predecessor 69f7991a305b54ebfbbab57c28fa646804981151.
PREVIOUS_OUTCOMES = "bd027018"
PREVIOUS_BLOCKS = ("1827d0fd", "84390954", "eb53bfc6")


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def require_context(block):
    for phrase in (
        "at least two", "attributable credible source items",
        "learner's actual diagram or trace", "benefit, access constraint or harm",
        "documented fact, interpretation and reasoned inference",
        "equal access", "challenge one contextual claim",
        "source titles and locators", "reviewer feedback or clarification",
    ):
        if phrase not in block:
            raise ValueError(phrase)


class SEFComputingContextTests(unittest.TestCase):
    def test_preserve_predecessors_and_require_context(self):
        source = COURSE.read_text(encoding="utf-8")
        learning = source.split("\n## Learning outcomes\n", 1)[1].split("\n## Modules\n", 1)[0]
        self.assertEqual(checksum(learning.split("- **SEF1-O8:**", 1)[0].rstrip()),
                         PREVIOUS_OUTCOMES)
        modules = source.split("\n## Modules\n", 1)[1].split("\n## Completion requirements\n", 1)[0]
        section = modules.split("### Module 8 — ", 1)[1]
        self.assertIn("- SEF1-O8\n", section)
        self.assertLess(section.index("**Model Boundaries**"),
                        section.index("**Computing developments in historical and societal context**"))
        self.assertIn("**Prerequisites:** none", source)
        blocks = [m.group(0).rstrip() for m in re.finditer(
            r"(?m)^- \*\*SEF1-AS\d+\*\* \(required [^\n]+\n(?:  +[^\n]+\n?)+", source)]
        self.assertEqual(len(blocks), 3)
        self.assertTrue(blocks[2].startswith("- **SEF1-AS4**"))
        self.assertEqual(sum("SEF1-O8" in b for b in blocks), 1)
        self.assertIn(", SEF1-O8\n", blocks[2])
        flat = " ".join(blocks[2].split())
        require_context(flat)
        for phrase in ("attributable credible source items", "benefit, access constraint or harm",
                       "documented fact, interpretation and reasoned inference"):
            with self.subTest(phrase=phrase):
                with self.assertRaisesRegex(ValueError, phrase):
                    require_context(flat.replace(phrase, "removed"))
        self.assertIn("output and at least one selected fault from a clean start", flat)
        kept = []
        skipping = False
        for line in blocks[2].splitlines():
            if line.startswith("    RFC 0015 addition:"):
                skipping = True
                continue
            if skipping and line.startswith("    "):
                continue
            skipping = False
            kept.append(line)
        blocks[2] = "\n".join(kept).replace(
            "SEF1-AS4** (required program-to-output and contextual investigation)",
            "SEF1-AS3** (required program-to-output investigation)", 1,
        ).replace(", SEF1-O8\n", "\n", 1)
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS_BLOCKS)

    def test_missing_context_mapping_rejected(self):
        source = COURSE.read_text(encoding="utf-8")
        damaged = source.replace("  - Outcomes: SEF1-O5, SEF1-O6, SEF1-O7, SEF1-O8\n",
                                 "  - Outcomes: SEF1-O5, SEF1-O6, SEF1-O7\n", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF1.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECKER), "--course", str(target)],
                                    cwd=ROOT, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF1-O8", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
