"""RFC 0018: bounded task evaluation and exact predecessor contracts."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEF = ROOT / "curriculum" / "SEF"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Immediate predecessor: 46df4ca699c8d0f9b9fe3bab2366f6ee6c097285.
PREVIOUS = {
    "SEF9": ("ebc1dacf", ("299adf9b", "32fcf386", "0abd68bc", "5731ce8b", "450a473a", "de6d4cb3", "af072c06", "b4b04155")),
    "SEF10": ("feef345b", ("d6eb38d3", "8a5e0d49", "2c5fc886", "e71f8014")),
}


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def assessment_blocks(source, code):
    return [m.group(0).rstrip() for m in re.finditer(
        rf"(?m)^- \*\*{code}-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+", source
    )]


def require_evaluation(block, phrases):
    for phrase in phrases:
        if phrase not in block:
            raise ValueError(phrase)


class HumanCenteredLiteracyTests(unittest.TestCase):
    def test_predecessors_and_new_contracts(self):
        for code, previous_id, successor, count, outcomes in (
            ("SEF9", 14, 17, 8, 29), ("SEF10", 4, 5, 4, 10),
        ):
            with self.subTest(course=code):
                source = (SEF / f"{code}.md").read_text(encoding="utf-8")
                defined = re.findall(rf"(?m)^- \*\*{code}-O\d+:\*\*.*$", source)
                self.assertEqual(len(defined), outcomes)
                prior = defined[:-1] if code == "SEF9" else defined
                self.assertEqual(checksum("\n".join(prior)), PREVIOUS[code][0])
                blocks = assessment_blocks(source, code)
                self.assertEqual(len(blocks), count)
                self.assertTrue(blocks[-1].startswith(f"- **{code}-AS{successor}**"))
                phrases = (
                    ("contrasting context", "safe recovery", "same meaningful task",
                     "actual inspectable behavior", "actual independent reader feedback",
                     "synthetic scenario is not an observed participant study")
                    if code == "SEF9" else
                    ("contrasting access context", "safe recovery conditions",
                     "actual local behavior", "barrier/mitigation comparison",
                     "labeled self-replay", "No second project or separate participant study")
                )
                require_evaluation(blocks[-1], phrases)
                for phrase in phrases:
                    with self.assertRaisesRegex(ValueError, re.escape(phrase)):
                        require_evaluation(blocks[-1].replace(phrase, "removed"), phrases)
                blocks[-1] = re.sub(r"(?m) RFC 0018 addition: .+$", "", blocks[-1])
                blocks[-1] = blocks[-1].replace(
                    f"{code}-AS{successor}**", f"{code}-AS{previous_id}**", 1
                ).replace(", SEF9-O29\n", "\n", 1)
                self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS[code][1])
                modules = source.split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1
                )[0]
                if code == "SEF9":
                    module = modules.split("### Module 6 — ", 1)[1].split("### Module 7 — ", 1)[0]
                    self.assertIn("- SEF9-O29\n", module)
                    self.assertLess(module.index("**Usable CLI help and public failure messages**"),
                                    module.index("**Task-based evaluation under access constraints**"))
                else:
                    module = modules.split("### Module 5 — ", 1)[1].split("### Module 6 — ", 1)[0]
                    self.assertLess(module.index("**Accessible interfaces and explanations**"),
                                    module.index("**Verify a representative task under a constraint**"))

    def test_missing_outcome_mapping_rejected(self):
        source = (SEF / "SEF9.md").read_text(encoding="utf-8")
        damaged = source.replace(", SEF9-O29\n  - Work:", "\n  - Work:", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF9.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECKER), "--course", str(target)],
                                    cwd=ROOT, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF9-O29", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
