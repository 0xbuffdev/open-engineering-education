"""RFC 0007 regression checks for SEF2 contract continuity."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "curriculum" / "SEF" / "SEF2.md"

# Public predecessor: 2767668450faab126d5ea7a39c38ff8a744612c3.
OLD_OUTCOMES = "4fa3755a"
OLD_ASSESSMENTS = [
    "c17994e7", "ffea0cc9", "db00791f", "3607837a", "f773344d", "121ef80a",
]


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


class FoundationalLanguageLiteracyTests(unittest.TestCase):
    def setUp(self):
        self.source = COURSE.read_text(encoding="utf-8")
        self.learning = self.source.split("\n## Learning outcomes\n", 1)[1].split(
            "\n## Modules\n", 1
        )[0].strip()
        self.modules = self.source.split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        completion = self.source.split("\n## Completion requirements\n", 1)[1].split(
            "### Completion decision", 1
        )[0]
        self.blocks = {
            m.group(1): m.group(0).rstrip()
            for m in re.finditer(
                r"(?m)^- \*\*(SEF2-AS\d+)\*\* \(required [^\n]+\n(?:  - .+\n?)+",
                completion,
            )
        }

    def test_predecessor_contracts_retained(self):
        self.assertEqual(
            checksum(self.learning.split("- **SEF2-O13:**", 1)[0].rstrip()),
            OLD_OUTCOMES,
        )
        self.assertEqual(list(self.blocks), [
            "SEF2-AS1", "SEF2-AS2", "SEF2-AS7",
            "SEF2-AS4", "SEF2-AS9", "SEF2-AS8",
        ])
        retained = []
        for aid, block in self.blocks.items():
            if aid == "SEF2-AS7":
                block = re.sub(
                    r"^.+$",
                    "- **SEF2-AS3** (required state-ownership and debugging investigation)",
                    block, count=1, flags=re.M,
                ).replace(", SEF2-O13\n", "\n", 1)
            elif aid == "SEF2-AS9":
                block = block.replace(
                    "SEF2-AS9** (required persistent command-line application and bounded data modeling)",
                    "SEF2-AS5** (required persistent command-line application)", 1,
                ).replace(", SEF2-O15\n", "\n", 1)
                block = re.sub(r"(?m) RFC 0016 addition: .+$", "", block)
            elif aid == "SEF2-AS8":
                block = block.replace("SEF2-AS9 task manager", "SEF2-AS5 task manager", 1).replace(
                    "persistence from AS9 remain correct", "persistence from AS5 remain correct", 1,
                )
                block = re.sub(
                    r"^.+$",
                    "- **SEF2-AS6** (required object abstractions and typing investigation)",
                    block, count=1, flags=re.M,
                ).replace(", SEF2-O14\n", "\n", 1)
            if aid in {"SEF2-AS7", "SEF2-AS8"}:
                block = re.sub(
                    r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
                    r"\1", block,
                )
            retained.append(checksum(block))
        self.assertEqual(retained, OLD_ASSESSMENTS)

    def test_new_outcomes_have_preparation_and_required_evidence(self):
        self.assertEqual(len(re.findall(r"(?m)^### Module ", self.modules)), 11)
        self.assertIn("**Prerequisites:** [SEF1](SEF1.md)", self.source)
        self.assertIn("**Status:** `draft`", self.source)
        for oid, aid, owners, terms in (
            ("SEF2-O13", "SEF2-AS7", (4, 6), (
                "enclosing binding", "independently configured", "late-binding",
                "normal, empty and boundary", "declarative rule", "not necessarily pure",
            )),
            ("SEF2-O14", "SEF2-AS8", (11,), (
                "two concrete element types", "parametric reuse", "distinct tags",
                "unknown tags", "mismatched payloads", "runtime validation",
                "independent of the implementation",
            )),
        ):
            with self.subTest(outcome=oid):
                self.assertIn(f"**{oid}:**", self.learning)
                for number in owners:
                    module = re.search(
                        rf"(?ms)^### Module {number} — .*?(?=^### Module |\Z)",
                        self.modules,
                    )
                    self.assertIsNotNone(module)
                    self.assertIn(f"- {oid}\n", module.group(0))
                for key, block in self.blocks.items():
                    mapped = re.search(r"(?m)^  - Outcomes: (.+)$", block).group(1)
                    self.assertEqual(oid in mapped, key == aid)
                for term in terms:
                    self.assertIn(term, self.blocks[aid])
        for module in re.split(r"(?m)^### Module ", self.modules)[1:]:
            numbers = [int(x) for x in re.findall(r"(?m)^(\d+)\. \*\*", module)]
            self.assertEqual(numbers, list(range(1, len(numbers) + 1)))


if __name__ == "__main__":
    unittest.main()
