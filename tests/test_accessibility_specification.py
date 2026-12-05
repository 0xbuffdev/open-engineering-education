"""Check the adopted document boundaries for RFC 0031."""
from pathlib import Path
import unittest


SPEC = Path(__file__).resolve().parents[1] / "spec"


class AccessibilitySpecificationTests(unittest.TestCase):
    def test_required_scope_and_evidence(self):
        requirements = {
            "course-format": ("accessible equivalents", "explicitly migrated"),
            "implementation-boundary": (
                "complete required web process", "WCAG 2.2 Level AA",
                "WCAG2ICT", "actual exit/result semantics",
            ),
            "evidence-rules": (
                "same published success condition", "functional constraint",
                "pending or not demonstrated", "reconsideration",
            ),
            "conformance": (
                "manual inspection or interaction testing",
                "historical evidence against its actual course and specification revisions",
            ),
        }
        for document, clauses in requirements.items():
            content = " ".join((SPEC / f"{document}.md").read_text().split())
            for clause in clauses:
                with self.subTest(document=document, clause=clause):
                    self.assertIn(clause, content)
