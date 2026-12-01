"""RFC 0008 checks for preserved course contracts and bounded machine literacy."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEF = ROOT / "curriculum" / "SEF"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Pinned to the public predecessor fa7f96de919ec84473057b5b2fdb01815c72fa87.
PREDECESSORS = {
    "SEF6": (
        "935fe456",
        ("0b6c813c", "99e8c1bd", "75d85d76", "2626ebf0",
         "84dd7925", "2026f5bc", "b3898d17"),
        "required multi-file program and defined pointer trace",
        ("SEF6-O17", "SEF6-O18"),
    ),
    "SEF7": (
        "18ab4131",
        ("54945074", "ff29d0df", "5f7a4b0f", "88ea06dd",
         "47f57310", "e95b0b86", "2fedbd2e"),
        "required child execution, signals and reaping",
        ("SEF7-O15",),
    ),
}


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def parts(code):
    source = (SEF / f"{code}.md").read_text(encoding="utf-8")
    learning = source.split("\n## Learning outcomes\n", 1)[1].split(
        "\n## Modules\n", 1
    )[0].rstrip()
    modules = source.split("\n## Modules\n", 1)[1].split(
        "\n## Completion requirements\n", 1
    )[0]
    completion = source.split("\n## Completion requirements\n", 1)[1].split(
        "### Completion decision", 1
    )[0]
    blocks = {
        m.group(1): m.group(0).rstrip()
        for m in re.finditer(
            rf"(?m)^- \*\*({code}-AS\d+)\*\* \(required [^\n]+\n(?:  - .+\n?)+",
            completion,
        )
    }
    return source, learning, modules, blocks


class MachineMemoryLiteracyTests(unittest.TestCase):
    def test_all_predecessor_obligations_preserved(self):
        for code, (outcomes, assessments, header, additions) in PREDECESSORS.items():
            with self.subTest(course=code):
                _, learning, _, blocks = parts(code)
                self.assertEqual(
                    checksum(learning.split(f"- **{additions[0]}:**", 1)[0].rstrip()),
                    outcomes,
                )
                self.assertEqual(
                    list(blocks), [f"{code}-AS{i}" for i in
                                   ((1, 8, 3, 9, 10, 6, 7) if code == "SEF7"
                                    else (1, 8, 3, 4, 5, 6, 7))]
                )
                retained = list(blocks.values())
                retained[1] = re.sub(
                    r"(?m)^- \*\*.+?\*\* \(required [^\n]+\)$",
                    f"- **{code}-AS2** ({header})",
                    retained[1], count=1,
                ).replace(", " + ", ".join(additions) + "\n", "\n", 1)
                retained[1] = re.sub(
                    r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
                    r"\1", retained[1],
                )
                if code == "SEF6":
                    retained[6] = retained[6].replace(
                        "SEF6-AS1, AS8, AS3–AS6", "SEF6-AS1–AS6"
                    )
                if code == "SEF7":
                    retained[3] = retained[3].replace(
                        "SEF7-AS9** (required two-process pipes, eof and bounded coordination)",
                        "SEF7-AS4** (required two-process pipes and eof)",
                        1,
                    ).replace(", SEF7-O16\n", "\n", 1)
                    retained[3] = re.sub(
                        r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
                        r"\1", retained[3],
                    )
                if code == "SEF7":
                    retained[4] = retained[4].replace(
                        "SEF7-AS10** (required common network reasoning and blocking loopback tcp and framing)",
                        "SEF7-AS5** (required blocking loopback tcp and framing)", 1,
                    ).replace(", SEF7-O17\n", "\n", 1)
                    retained[4] = re.sub(
                        r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
                        r"\1", retained[4],
                    )
                self.assertEqual(tuple(map(checksum, retained)), assessments)

    def test_new_outcomes_have_required_distinct_evidence(self):
        for code, outcome, module, terms in (
            ("SEF6", "SEF6-O17", 2, (
                "nested-call trace", "return destination", "automatic lifetime",
                "target storage placement",
            )),
            ("SEF6", "SEF6-O18", 3, (
                "equal-length access sequences", "line groupings", "changed stride",
                "out-of-bounds", "do not claim actual cache events",
            )),
            ("SEF7", "SEF7-O15", 2, (
                "ordinary private variable", "unchanged parent state",
                "different backing frames", "invalid/unmapped access", "reap the child",
                "eager physical copying", "physical identity",
            )),
        ):
            with self.subTest(outcome=outcome):
                source, learning, modules, blocks = parts(code)
                self.assertIn(f"**{outcome}:**", learning)
                owner = re.search(
                    rf"(?ms)^### Module {module} — .*?(?=^### Module |\Z)", modules
                )
                self.assertIsNotNone(owner)
                self.assertIn(f"- {outcome}\n", owner.group(0))
                successor = blocks[f"{code}-AS8"]
                for term in terms:
                    self.assertIn(term, successor)
                for name, block in blocks.items():
                    mapping = re.search(r"(?m)^  - Outcomes: (.+)$", block).group(1)
                    self.assertEqual(outcome in mapping.split(", "), name == f"{code}-AS8")
                damaged = source.replace(f", {outcome}\n", "\n", 1)
                # Remove the exact mapping even when the outcome is not last.
                if damaged == source:
                    damaged = source.replace(f", {outcome},", ",", 1)
                self.assertNotEqual(damaged, source)
                with tempfile.TemporaryDirectory() as directory:
                    target = Path(directory) / f"{code}.md"
                    target.write_text(damaged, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(CHECKER), "--course", str(target)],
                        cwd=ROOT, capture_output=True, text=True, check=False,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(outcome, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
