"""RFC 0013: preserve predecessor contracts and test process/resource evidence."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF9.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Pinned predecessor edf138d62174a78de73aee6f711c0119367e44be.
PREVIOUS_OUTCOMES = "5ad06e2e"
PREVIOUS_BLOCKS = ("8270aa85", "32fcf386", "5b98f17f", "c6cdc83c", "450a473a", "de6d4cb3", "af072c06", "9a57fbc6")


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


class ProfessionalProcessResourceTests(unittest.TestCase):
    def test_predecessors_and_required_evidence(self):
        source = COURSE.read_text(encoding="utf-8")
        learning = source.split("\n## Learning outcomes\n", 1)[1].split("\n## Modules\n", 1)[0]
        self.assertEqual(checksum(learning.split("- **SEF9-O25:**", 1)[0].rstrip()), PREVIOUS_OUTCOMES)
        modules = source.split("\n## Modules\n", 1)[1].split("\n## Completion requirements\n", 1)[0]
        completion = source.split("\n## Completion requirements\n", 1)[1].split("### Completion decision", 1)[0]
        blocks = [m.group(0).rstrip() for m in re.finditer(
            r"(?m)^- \*\*SEF9-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+", completion)]
        self.assertEqual(len(blocks), 8)
        for i, outcome, assessment, terms in (
            (0, "SEF9-O25", "SEF9-AS13", ("two credible delivery processes", "Before implementation",
             "actual focused effort", "revise the forecast", "actual acceptance/release authority")),
            (7, "SEF9-O26", "SEF9-AS17", ("equivalent useful workload", "actual indicator",
             "conversion assumptions", "alone are not energy or emissions", "carbon-intensity")),
        ):
            self.assertTrue(blocks[i].startswith(f"- **{assessment}**"))
            self.assertEqual(sum(outcome in b for b in blocks), 1)
            declared = re.search(r"(?m)^  - Outcomes: (.+)$", blocks[i])
            self.assertIsNotNone(declared)
            self.assertIn(outcome, declared.group(1).split(", "))
            for term in terms:
                self.assertIn(term, blocks[i])
        for n, outcome in ((2, "SEF9-O25"), (3, "SEF9-O26"), (9, "SEF9-O25"), (9, "SEF9-O26")):
            section = re.search(rf"(?ms)^### Module {n} — .*?(?=^### Module |\Z)", modules)
            self.assertIn(f"- {outcome}\n", section.group(0))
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
        blocks[0] = blocks[0].replace(
            "SEF9-AS13** (required requirements, acceptance, threat model, process and revisable delivery plan)",
            "SEF9-AS9** (required requirements, acceptance, threat model and traceable delivery plan)", 1,
        ).replace(", SEF9-O25\n", "\n", 1)
        blocks[7] = blocks[7].replace(
            "SEF9-AS14** (required non-AI professional ethics, licensing, privacy, accessibility and resource reasoning)",
            "SEF9-AS8** (required non-AI professional ethics, licensing, privacy and accessible communication)", 1,
        ).replace(", SEF9-O26\n", "\n", 1).replace("used in SEF9-AS13,", "used in SEF9-AS9,", 1)
        for i in (0, 7):
            blocks[i] = re.sub(r"(?m) RFC 0013 addition: .+$", "", blocks[i])
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS_BLOCKS)

    def test_missing_mapping_rejected(self):
        source = COURSE.read_text(encoding="utf-8")
        for outcome in ("SEF9-O25", "SEF9-O26"):
            with self.subTest(outcome=outcome):
                damaged = re.sub(
                    r"(?m)^(  - Outcomes: .+)$",
                    lambda match: match.group(1).replace(f", {outcome}", ""),
                    source,
                )
                self.assertNotEqual(damaged, source)
                with tempfile.TemporaryDirectory() as directory:
                    target = Path(directory) / "SEF9.md"
                    target.write_text(damaged, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(CHECKER), "--course", str(target)],
                        cwd=ROOT, capture_output=True, text=True, check=False)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(outcome, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
