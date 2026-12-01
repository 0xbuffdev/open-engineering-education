"""RFC 0006 regression checks for prior contracts and new evidence."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEF = ROOT / "curriculum" / "SEF"
CHECKER = ROOT / "scripts" / "check-outcome-curriculum.py"
# Pinned to public predecessor 11e774a0550cfb65b39c9cb0d94a741f27088286.
OLD_SEF11_OUTCOMES = "afb699a4"
OLD_SEF11_ASSESSMENTS = ["08146f3c","a81e6950","b3442e15","7533d4b6","5f844bdd","4fc20f9c"]


def checksum(value):
    digest = 2166136261
    for char in value:
        digest = ((digest ^ ord(char)) * 16777619) & 0xFFFFFFFF
    return f"{digest:08x}"


def parts(source):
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
            r"(?m)^- \*\*(SEF(?:11|4)-AS\d+)\*\* \(required [^\n]+\n(?:  - .+\n?)+",
            completion,
        )
    }
    return learning, modules, blocks


class FormalComputationalReasoningTests(unittest.TestCase):
    def test_sef11_previous_obligations_preserved(self):
        learning, _, blocks = parts((SEF / "SEF11.md").read_text(encoding="utf-8"))
        self.assertEqual(
            checksum(learning.split("- **SEF11-O11:**", 1)[0].rstrip()),
            OLD_SEF11_OUTCOMES,
        )
        predecessor = blocks["SEF11-AS7"].replace(
            "SEF11-AS7** (required growth, recurrence, graph, state and formal-language reasoning)",
            "SEF11-AS5** (required growth, recurrence, graph and state reasoning)", 1,
        ).replace(", SEF11-O11\n", "\n", 1)
        predecessor = re.sub(
            r"(?m)^(  - (?:Work|Criteria|Evidence): .+?) In addition, .+$",
            r"\1", predecessor,
        )
        retained = [blocks[f"SEF11-AS{i}"] for i in range(1, 5)]
        retained.extend((predecessor, blocks["SEF11-AS6"]))
        self.assertEqual([checksum(x) for x in retained], OLD_SEF11_ASSESSMENTS)

    def test_new_outcomes_require_specific_evidence(self):
        for code, oid, aid, module, retired, terms in (
            ("SEF11", "O11", "AS7", 8, "AS5", (
                "transition table", "empty string", "parse tree", "unrestricted",
                "indistinguishable-prefix", "regular expressions", "invalid",
            )),
            ("SEF4", "O15", "AS8", 7, "AS6", (
                "halting-problem", "pseudo-polynomial", "certificate",
                "polynomial-time reduction", "both directions", "P versus NP is open",
                "source-equals-target", "NP-completeness",
            )),
        ):
            with self.subTest(course=code):
                source = (SEF / f"{code}.md").read_text(encoding="utf-8")
                learning, modules, blocks = parts(source)
                identifier = f"{code}-{oid}"
                self.assertIn(f"**{identifier}:**", learning)
                owner = re.search(
                    rf"(?ms)^### Module {module} — .*?(?=^### Module |\Z)",
                    modules,
                )
                self.assertIsNotNone(owner)
                self.assertIn(f"- {identifier}\n", owner.group(0))
                self.assertNotIn(f"{code}-{retired}", blocks)
                successor = blocks[f"{code}-{aid}"]
                for term in terms:
                    self.assertIn(term.lower(), successor.lower())
                for name, block in blocks.items():
                    mapped = re.search(r"(?m)^  - Outcomes: (.+)$", block).group(1)
                    self.assertEqual(identifier in mapped, name == f"{code}-{aid}")
                damaged = source.replace(f", {identifier}\n", "\n", 1)
                self.assertNotEqual(damaged, source)
                with tempfile.TemporaryDirectory() as folder:
                    path = Path(folder) / f"{code}.md"
                    path.write_text(damaged, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(CHECKER), "--course", str(path)],
                        cwd=ROOT, text=True, capture_output=True, check=False,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(identifier, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
