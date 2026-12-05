"""OT-I07 negative tests at the verified-source projection boundary."""
from __future__ import annotations

import hashlib
import unittest

from tooling.oee_toolkit.navigation import export_navigation, lesson_view
from tooling.oee_toolkit.release_source import ReleaseSource
from tooling.oee_toolkit.source import SourceError


ROOT = """# Curriculum

## Choose a program

| Code | Program | Course files in this revision | Catalog |
| --- | --- | --- | --- |
| \x60FXT\x60 | Fixture | 2 core, 1 elective | [Explore FXT](FXT/README.md) |
"""

CATALOG = """# Fixture

## Courses

| Course | Title | Duration | Prerequisites | Kind | Status |
| --- | --- | --- | --- | --- | --- |
| [FXT1](FXT1.md) | First | 1 week | — | \x60course\x60 | Core · draft |
| [FXT3](FXT3.md) | Third | 1 week | FXT1 | \x60course\x60 | Core · draft |
| [FXT2](FXT2.md) | Elective | 1 week | FXT3 | \x60course\x60 | **Elective · draft** |
"""

COURSE = """# {code} — Example

**Program:** FXT — Fixture
**Type:** course
**Prerequisites:** {prereq}
**Duration:** 1 week
**Status:** draft
**Specification:** v0.2.0

## Overview

Example.

## Learning outcomes

- **{code}-O1:** Diagnose an unfamiliar request failure using observations.

## Modules

### Module 1 — Diagnosis

#### Outcomes

- {code}-O1

#### Lessons

1. **First** — Diagnose a failure.
   Use an independent observation.
2. **Second**

*Optional practice:* Compare two different traces.

## Completion requirements

- **{code}-AS1** — Diagnosis
  - Outcomes: {code}-O1
  - Work: diagnose a failure.
  - Criteria: demonstrate causal evidence and reproducible verification.
  - Evidence: trace and explanation.
"""


def snapshot(*, catalog=CATALOG, root=ROOT, prereqs=None):
    """Synthetic in-memory verified-source seam; not a signed release."""
    prereqs = prereqs or {"FXT1": "none", "FXT3": "FXT1", "FXT2": "FXT3"}
    files = {"curriculum/README.md": root.encode(),
             "curriculum/FXT/README.md": catalog.encode()}
    for code, prereq in prereqs.items():
        files[f"curriculum/FXT/{code}.md"] = COURSE.format(
            code=code, prereq=prereq).encode()
    manifest = {"releaseId": "2099.01.1",
                "source": {"commit": "a" * 40},
                "files": [{"path": path, "sha256": hashlib.sha256(data).hexdigest()}
                          for path, data in files.items()]}
    return ReleaseSource(manifest, "b" * 64, files)


class NavigationTests(unittest.TestCase):
    def test_order_membership_and_optional_metadata(self):
        navigation = export_navigation(snapshot())
        courses = navigation["programs"][0]["courses"]
        self.assertEqual([c["code"] for c in courses], ["FXT1", "FXT3", "FXT2"])
        self.assertEqual([c["membership"] for c in courses], ["core", "core", "elective"])
        self.assertNotIn("workload", courses[0])
        lessons = courses[0]["modules"][0]["lessons"]
        self.assertEqual(lessons[0]["objective"],
                         "Diagnose a failure.\n   Use an independent observation.")
        self.assertEqual(lessons[1]["title"], "Second")
        self.assertNotIn("objective", lessons[1])

    def test_catalog_errors_fail_closed(self):
        variants = [
            CATALOG.replace("(FXT3.md)", "(../FXT3.md)"),
            CATALOG.replace("[FXT3]", "[FXT1]"),
            CATALOG.replace("| FXT1 |", "| FXT2 |"),
            CATALOG.replace("Core · draft", "Unspecified · draft", 1),
            CATALOG.replace("**Elective · draft**", "Core · draft"),
            CATALOG.replace("Kind | Status", "Kind | Unknown"),
            CATALOG.replace("| [FXT2](FXT2.md) |", "| [OTHER2](OTHER2.md) |"),
            CATALOG.replace("| FXT3 |", "| FXT1 |"),
        ]
        for variant in variants:
            with self.subTest(catalog=variant), self.assertRaises(SourceError):
                export_navigation(snapshot(catalog=variant))

    def test_explicit_inherited_scope(self):
        courses = export_navigation(snapshot(prereqs={
            "FXT1": "none", "FXT3": "FXT1",
            "FXT2": "FXT3 (including FXT1)",
        }))["programs"][0]["courses"]
        self.assertEqual(courses[-1]["prerequisites"], ["FXT3", "FXT1"])
        with self.assertRaises(SourceError):
            export_navigation(snapshot(prereqs={
                "FXT1": "none", "FXT3": "FXT1", "FXT2": "FXT3, FXT1",
            }))

    def test_bad_catalog_order(self):
        lines = CATALOG.splitlines()
        lines[-3], lines[-2] = lines[-2], lines[-3]
        with self.assertRaises(SourceError):
            export_navigation(snapshot(catalog="\n".join(lines) + "\n"))

    def test_lesson_ambiguity(self):
        with self.assertRaises(SourceError):
            lesson_view({"ordinal": 1, "raw": "**Title** — objective\nambiguous",
                         "location": {"path": "curriculum/FXT/FXT1.md", "line": 5}})


if __name__ == "__main__":
    unittest.main()
