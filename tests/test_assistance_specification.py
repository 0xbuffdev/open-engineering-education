"""Guard the RFC 0030 document boundaries; not an automated mastery test."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class AssistanceSpecificationTests(unittest.TestCase):
    def setUp(self):
        self.evidence = read("spec/evidence-rules.md")
        self.policy = self.evidence.split(
            "## 8. Assistance profiles and learner ownership", 1
        )[1]
        self.flat = " ".join(self.policy.split())
        self.format = " ".join(read("spec/course-format.md").split())
        self.conformance = " ".join(read("spec/conformance.md").split())

    def test_profiles_preserve_individual_competence(self):
        for profile in ("independent", "collaborative", "delegated"):
            self.assertEqual(self.policy.count(f"| `{profile}` |"), 1)
        self.assertIn(
            "Delegation of the entire assessed capability is insufficient",
            self.flat,
        )
        self.assertIn(
            "Artifact correctness, assistance compliance, and individual "
            "demonstrated capability are distinct questions.", self.flat
        )
        self.assertIn(
            "Permissions for one group MUST NOT be applied to another.",
            self.flat,
        )

    def test_access_privacy_and_insufficient_evidence(self):
        for clause in (
            "a route without AI use MUST be available",
            "MUST NOT be universal submission or acceptance requirements",
            "MUST NOT be decisive evidence of misconduct or mastery",
            "Insufficient evidence alone MUST NOT be treated as misconduct.",
            "An AI output is not a qualified independent reviewer sign-off.",
        ):
            self.assertIn(clause, self.flat)

    def test_prospective_transition_and_no_new_grammar(self):
        self.assertIn(
            "Existing contracts continue under their published requirements "
            "until explicitly reviewed and migrated.", self.flat
        )
        self.assertIn("An absent profile is not unrestricted permission", self.flat)
        self.assertIn("Do not infer a profile for an unchanged contract", self.flat)
        self.assertIn(
            "No additional metadata field or machine-readable profile "
            "grammar is required.", self.format
        )
        self.assertIn(
            "absence of a new profile declaration in an unchanged existing "
            "assessment does not alone establish non-conformance",
            self.conformance,
        )
        self.assertIn("the applicable specification revision", self.conformance)

    def test_existing_readiness_and_governance_boundary(self):
        self.assertIn(
            "Existing readiness thresholds in [Status Labels](status-labels.md) "
            "are unchanged.", self.flat
        )
        self.assertIn("at least one learner", read("spec/status-labels.md").lower())
        self.assertIn("at least two learners", read("spec/status-labels.md").lower())
        self.assertIn(
            "- **Decision:** Accepted for implementation",
            read("rfcs/0030-assistance-and-learner-ownership.md"),
        )


if __name__ == "__main__":
    unittest.main()
