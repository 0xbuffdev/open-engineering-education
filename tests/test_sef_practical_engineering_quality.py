"""RFC 0012: exact predecessor obligations and new quality evidence."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEF = ROOT / "curriculum" / "SEF"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"

# Pinned predecessor 0463ce575e9b87ca022bc40255a315931071e3ee.
PREVIOUS = {
    "SEF5": ("1dc665e4", ("f6aac6c7", "b27f15a2", "a0ac412f", "030e0fe8", "787efaf8", "a5a74744", "fde5f29d")),
    "SEF9": ("25f290e1", ("8270aa85", "32fcf386", "5b98f17f", "c6cdc83c", "450a473a", "de6d4cb3", "26e47dad", "a9aa9e44")),
}


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def parts(code):
    source = (SEF / f"{code}.md").read_text(encoding="utf-8")
    learning = source.split("\n## Learning outcomes\n", 1)[1].split(
        "\n## Modules\n", 1)[0].rstrip()
    modules = source.split("\n## Modules\n", 1)[1].split(
        "\n## Completion requirements\n", 1)[0]
    completion = source.split("\n## Completion requirements\n", 1)[1].split(
        "### Completion decision", 1)[0]
    blocks = [m.group(0).rstrip() for m in re.finditer(
        rf"(?m)^- \*\*{code}-AS\d+\*\* \(required [^\n]+\n(?:  - .+\n?)+",
        completion)]
    return source, learning, modules, blocks


class PracticalEngineeringQualityTests(unittest.TestCase):
    def test_sef5_preserves_predecessors_and_requires_actual_quality_evidence(self):
        source, learning, modules, blocks = parts("SEF5")
        self.assertEqual(len(blocks), 7)
        self.assertEqual(checksum(learning), PREVIOUS["SEF5"][0])
        for term in ("risk-ranked", "incomplete suite", "seeded defect",
                     "independently derived", "not an instrumented percentage"):
            self.assertIn(term, blocks[1])
        for term in ("unfamiliar bounded maintenance request", "deprecated API",
                     "actual focused migration", "warning", "independent reviewer"):
            self.assertIn(term, blocks[6])
        self.assertIn("**Risk-based test selection and coverage limits**", modules)
        self.assertIn("**Investigate an unfamiliar local dependency**", modules)
        self.assertIn("**Deprecation and compatible migration**", modules)
        blocks[1] = blocks[1].replace(
            "SEF5-AS8** (required failure reproduction, risk-based verification and meaningful test design)",
            "SEF5-AS2** (required failure reproduction and meaningful test design)", 1,
        )
        blocks[1] = re.sub(
            r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
            r"\1", blocks[1],
        )
        blocks[6] = blocks[6].replace(
            "SEF5-AS9** (required maintainable design, unfamiliar dependency maintenance and accessible quality review)",
            "SEF5-AS7** (required maintainable design, interface contracts and accessible quality review)", 1,
        )
        blocks[6] = re.sub(
            r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
            r"\1", blocks[6],
        )
        blocks[5] = blocks[5].replace(
            "SEF5-AS1, SEF5-AS8 and SEF5-AS3–AS5.", "SEF5-AS1–AS5.", 1)
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS["SEF5"][1])

    def test_sef9_preserves_predecessors_and_requires_lifecycle_evidence(self):
        source, learning, modules, blocks = parts("SEF9")
        self.assertEqual(len(blocks), 8)
        self.assertEqual(checksum(learning.split("- **SEF9-O24:**", 1)[0].rstrip()),
                         PREVIOUS["SEF9"][0])
        self.assertEqual(sum("SEF9-O24" in b for b in blocks), 1)
        self.assertIn(", SEF9-O24\n", blocks[6])
        for term in ("build-time and runtime configuration", "precedence",
                     "invalid-setting", "restore a known-good setting", "retirement",
                     "modeled lifecycle actions", "rollback from data restoration"):
            self.assertIn(term, blocks[6])
        for n in (2, 9):
            m = re.search(rf"(?ms)^### Module {n} — .*?(?=^### Module |\Z)", modules)
            self.assertIn("- SEF9-O24\n", m.group(0))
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
        for index in (0, 7):
            blocks[index] = re.sub(r"(?m) RFC 0013 addition: .+$", "", blocks[index])
        blocks[6] = blocks[6].replace(
            "SEF9-AS12** (required integrated feature delivery, lifecycle and independent ownership defense)",
            "SEF9-AS7** (required integrated feature delivery and independent ownership defense)", 1,
        ).replace(", SEF9-O24\n", "\n", 1)
        blocks[6] = re.sub(
            r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
            r"\1", blocks[6],
        )
        blocks[7] = blocks[7].replace(
            "SEF9-AS9, SEF9-AS11, SEF9-AS10, SEF9-AS4–SEF9-AS6 and SEF9-AS12.",
            "SEF9-AS9, SEF9-AS11, SEF9-AS10 and SEF9-AS4–SEF9-AS7.", 1)
        self.assertEqual(tuple(map(checksum, blocks)), PREVIOUS["SEF9"][1])

    def test_missing_lifecycle_mapping_is_rejected(self):
        source, _, _, _ = parts("SEF9")
        damaged = source.replace(", SEF9-O24\n", "\n", 1)
        self.assertNotEqual(damaged, source)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "SEF9.md"
            target.write_text(damaged, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECKER), "--course", str(target)],
                cwd=ROOT, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEF9-O24", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
