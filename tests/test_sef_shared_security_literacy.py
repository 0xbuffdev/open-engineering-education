"""RFC 0009 preserves predecessor obligations and requires distinct security evidence."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF9.md"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Exact published predecessor at 837b3c139ba1cc8d7c70d90b3b678fa918c0222b.
OLD_OUTCOMES = "3b9a1230"
OLD_BLOCKS = (
    "44846c7d", "cfab5249", "4c1a2a57", "c6cdc83c",
    "450a473a", "de6d4cb3", "26e47dad", "66ab59a4",
)
IDS = (13, 11, 16, 15, 5, 6, 12, 17)


def checksum(value):
    result = 2166136261
    for char in value:
        result = ((result ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{result:08x}"


def parts():
    source = COURSE.read_text(encoding="utf-8")
    learning = source.split("\n## Learning outcomes\n", 1)[1].split(
        "\n## Modules\n", 1
    )[0]
    modules = source.split("\n## Modules\n", 1)[1].split(
        "\n## Completion requirements\n", 1
    )[0]
    completion = source.split("\n## Completion requirements\n", 1)[1].split(
        "### Completion decision", 1
    )[0]
    blocks = {
        m.group(1): m.group(0).rstrip()
        for m in re.finditer(
            r"(?m)^- \*\*(SEF9-AS\d+)\*\* \(required [^\n]+\n(?:  - .+\n?)+",
            completion,
        )
    }
    return source, learning, modules, blocks


class SharedSecurityLiteracyTests(unittest.TestCase):
    def test_all_twenty_predecessor_outcomes_and_eight_obligations_retained(self):
        _, learning, _, blocks = parts()
        self.assertEqual(
            checksum(learning.split("- **SEF9-O21:**", 1)[0].rstrip()),
            OLD_OUTCOMES,
        )
        self.assertEqual(list(blocks), [f"SEF9-AS{i}" for i in IDS])
        retained = list(blocks.values())
        # Undo only RFC 0017 additions and current successor references.
        retained[2] = retained[2].replace(
            "SEF9-AS16** (required focused peer code review, authorization, standards interpretation and regression repair)",
            "SEF9-AS10** (required focused peer code review, authorization and regression repair)", 1,
        ).replace(", SEF9-O28\n", "\n", 1)
        retained[2] = re.sub(r"(?m) RFC 0017 addition: .+$", "", retained[2])
        # Recover the RFC 0018 predecessor before older checksum comparisons.
        retained[7] = re.sub(r"(?m) RFC 0018 addition: .+$", "", retained[7])
        retained[7] = retained[7].replace("SEF9-AS17**", "SEF9-AS14**", 1).replace(", SEF9-O29\n", "\n", 1)
        retained[7] = retained[7].replace("SEF9-AS16,", "SEF9-AS10,", 1)
        retained[3] = retained[3].replace(
            "SEF9-AS15** (required common AI literacy, constrained assistant proposal and human verification)",
            "SEF9-AS4** (required constrained assistant proposal and human verification)", 1,
        ).replace(", SEF9-O27\n", "\n", 1)
        retained[3] = re.sub(r"(?m) RFC 0014 addition: .+$", "", retained[3])
        retained[7] = retained[7].replace("SEF9-AS15, SEF9-AS5–SEF9-AS6", "SEF9-AS4–SEF9-AS6", 1)
        retained[0] = retained[0].replace(", SEF9-O25\n", "\n", 1)
        retained[7] = retained[7].replace(
            "SEF9-AS14** (required non-AI professional ethics, licensing, privacy, accessibility and resource reasoning)",
            "SEF9-AS8** (required non-AI professional ethics, licensing, privacy and accessible communication)", 1,
        ).replace(", SEF9-O26\n", "\n", 1).replace("used in SEF9-AS13,", "used in SEF9-AS9,", 1)
        retained[7] = re.sub(r"(?m) RFC 0013 addition: .+$", "", retained[7])
        headers = (
            "required requirements, acceptance and traceable delivery plan",
            "required decision records, alternatives and supersession",
            "required focused peer code review and regression repair",
        )
        for index, outcome in enumerate(("SEF9-O21", "SEF9-O23", "SEF9-O22")):
            retained[index] = re.sub(
                r"(?m)^- \*\*SEF9-AS\d+\*\* \(required [^\n]+\)$",
                f"- **SEF9-AS{index + 1}** ({headers[index]})",
                retained[index], count=1,
            ).replace(f", {outcome}\n", "\n", 1)
            retained[index] = re.sub(
                r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
                r"\1", retained[index],
            )
        retained[6] = retained[6].replace(
            "SEF9-AS12** (required integrated feature delivery, lifecycle and independent ownership defense)",
            "SEF9-AS7** (required integrated feature delivery and independent ownership defense)", 1,
        ).replace(", SEF9-O24\n", "\n", 1)
        retained[6] = re.sub(
            r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
            r"\1", retained[6],
        )
        retained[7] = retained[7].replace(
            "SEF9-AS9, SEF9-AS11, SEF9-AS10, SEF9-AS4–SEF9-AS6 and SEF9-AS12.",
            "SEF9-AS1–AS7.",
        )
        self.assertEqual(tuple(map(checksum, retained)), OLD_BLOCKS)

    def test_security_outcomes_have_preparation_and_noninterchangeable_evidence(self):
        source, learning, modules, blocks = parts()
        for outcome, module, assessment, terms in (
            ("SEF9-O21", 1, "SEF9-AS13", (
                "actor/asset/trust-boundary", "unauthorized disclosure",
                "residual-risk owner", "falsifiable security requirement",
            )),
            ("SEF9-O22", 5, "SEF9-AS16", (
                "trusted in-process actor context", "deny-by-default",
                "unknown or missing identity", "before protected output or mutation",
                "preserved protected state", "seeded defect fails before repair",
            )),
            ("SEF9-O23", 2, "SEF9-AS11", (
                "SHA-256", "HMAC-SHA-256", "published vector or separate oracle",
                "wrong-key rejection", "fast hashes are not adequate password verifiers",
                "rotation, revocation and retirement", "without adding a fourth ADR",
            )),
        ):
            with self.subTest(outcome=outcome):
                self.assertIn(f"**{outcome}:**", learning)
                section = re.search(
                    rf"(?ms)^### Module {module} — .*?(?=^### Module |\Z)", modules
                )
                self.assertIsNotNone(section)
                self.assertIn(f"- {outcome}\n", section.group(0))
                for name, block in blocks.items():
                    mapping = re.search(r"(?m)^  - Outcomes: (.+)$", block).group(1)
                    self.assertEqual(outcome in mapping.split(", "), name == assessment)
                for term in terms:
                    self.assertIn(term, blocks[assessment])
                damaged = re.sub(
                    r"(?m)^(  - Outcomes: .+)$",
                    lambda m: m.group(1).replace(", " + outcome, ""),
                    source,
                )
                self.assertNotEqual(damaged, source)
                with tempfile.TemporaryDirectory() as directory:
                    target = Path(directory) / "SEF9.md"
                    target.write_text(damaged, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(CHECKER), "--course", str(target)],
                        cwd=ROOT, capture_output=True, text=True, check=False,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(outcome, result.stdout + result.stderr)
        self.assertIn("Module 5 authorization preparation precedes", source)

    def test_historical_successors_and_existing_professional_crosswalk(self):
        source, _, _, _ = parts()
        history = source.split("**RFC 0009 evidence compatibility:**", 1)[1]
        for old, new in ((1, 9), (2, 11), (3, 10)):
            self.assertIn(f"| `SEF9-AS{old}` | `SEF9-AS{new}` |", history)
        for outcome, module in ((17, 3), (18, 4), (19, 5), (20, 6)):
            self.assertIn(f"(`SEF9-O{outcome}`) | Module {module}", source)
        self.assertIn("**Prerequisites:** [SEF5](SEF5.md)", source)
        self.assertIn("**Status:** `draft`", source)


if __name__ == "__main__":
    unittest.main()
