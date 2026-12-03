"""AI program catalog, prerequisites and assessment ownership regressions."""

from pathlib import Path
import re
import unittest
from collections import defaultdict


ROOT = Path(__file__).resolve().parents[1]
AI = ROOT / "curriculum" / "AI"
ORDER = tuple(f"AI{i}" for i in range(1, 21))
CORE = ORDER[:16]
PREREQUISITES = {
    "AI1": ("SEF10",),
    "AI2": ("AI1",),
    "AI3": ("AI1",),
    "AI4": ("AI2",),
    "AI5": ("AI4",),
    "AI6": ("AI3", "AI5"),
    "AI7": ("AI5",),
    "AI8": ("AI7",),
    "AI9": ("AI8",),
    "AI10": ("AI9",),
    "AI11": ("AI9",),
    "AI12": ("AI3", "AI9"),
    "AI13": ("AI10", "AI11", "AI12"),
    "AI14": ("AI13",),
    "AI15": ("AI14",),
    "AI16": ("AI6", "AI15"),
    "AI17": ("AI9",),
    "AI18": ("AI6", "AI8"),
    "AI19": ("AI4",),
    "AI20": ("AI5",),
}


def metadata(source, name):
    match = re.search(rf"(?m)^\*\*{re.escape(name)}:\*\* (.+)$", source)
    assert match, name
    return match.group(1)


def assessment_blocks(source, code):
    section = source.split("\n## Completion requirements\n", 1)[1]
    markers = list(re.finditer(rf"(?m)^- \*\*({code}-AS\d+)\*\* ", section))
    return [
        (match.group(1), section[match.start():
         markers[i + 1].start() if i + 1 < len(markers) else len(section)])
        for i, match in enumerate(markers)
    ]


class AIProgramConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = (AI / "README.md").read_text(encoding="utf-8")
        cls.sources = {
            code: (AI / f"{code}.md").read_text(encoding="utf-8")
            for code in ORDER
        }

    def test_catalog_metadata_and_required_admission(self):
        rows = re.findall(
            r"(?m)^\| \[(AI\d+)\]\(\1\.md\) \| ([^|]+) \| "
            r"([^|]+) \| ([^|]+) \| ([^|]+) \|$",
            self.catalog,
        )
        self.assertEqual(tuple(row[0] for row in rows), ORDER)
        seen = {"SEF10"}
        for code, title, duration, prerequisite, track in rows:
            with self.subTest(course=code):
                source = self.sources[code]
                self.assertEqual(source.splitlines()[0], f"# {code} — {title}")
                self.assertEqual(metadata(source, "Duration"), duration)
                self.assertEqual(metadata(source, "Status").strip(chr(96)), "draft")
                self.assertEqual(metadata(source, "Specification").strip(chr(96)), "v0.2.0")
                self.assertEqual(metadata(source, "Type").strip(chr(96)),
                                 "project" if code == "AI16" else "course")
                expected_track = ("Required project" if code == "AI16"
                                  else "Required course" if code in CORE
                                  else "Elective")
                self.assertEqual(track, expected_track)
                refs = tuple(re.findall(r"\[((?:AI|SEF)\d+)\]\(",
                                        metadata(source, "Prerequisites")))
                self.assertEqual(refs, PREREQUISITES[code])
                direct = ", ".join(refs)
                if code == "AI16":
                    direct += "; verify AI1–AI15"
                self.assertEqual(prerequisite, direct)
                self.assertTrue(set(refs) <= seen)
                if code in CORE:
                    self.assertTrue(set(refs) <= set(CORE) | {"SEF10"})
                seen.add(code)
        closure = set()
        pending = list(PREREQUISITES["AI16"])
        while pending:
            code = pending.pop()
            if code not in closure:
                closure.add(code)
                pending.extend(PREREQUISITES.get(code, ()))
        self.assertEqual(closure, set(CORE[:-1]) | {"SEF10"})
        admission = dict(assessment_blocks(self.sources["AI16"], "AI16"))["AI16-AS1"]
        self.assertIn("each AI1–AI15 course", admission)
        self.assertIn("entry deferred", admission)
        self.assertIn("pass or valid approved equivalence", admission)

    def test_outcome_coverage_and_current_assessment_ownership(self):
        ownership = re.findall(
            r"(?m)^\| [^|\n]+ \| \[(AI\d+)\]\(\1\.md\) \| ([^|]+) \|$",
            self.catalog,
        )
        self.assertEqual(tuple(code for code, _ in ownership), ORDER)
        owner_map = dict(ownership)
        totals = [0, 0]
        core_totals = [0, 0]
        for code, source in self.sources.items():
            with self.subTest(course=code):
                outcomes = re.findall(rf"(?m)^- \*\*({code}-O\d+):\*\*", source)
                self.assertTrue(outcomes)
                self.assertEqual(len(outcomes), len(set(outcomes)))
                module_text = source.split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1)[0]
                taught = set(re.findall(rf"(?m)^- ({code}-O\d+)$", module_text))
                self.assertEqual(taught, set(outcomes))
                blocks = assessment_blocks(source, code)
                ids = [identifier for identifier, _ in blocks]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertEqual(re.findall(rf"{code}-AS\d+", owner_map[code]), ids)
                actual = defaultdict(set)
                for identifier, block in blocks:
                    for field in ("Outcomes", "Work", "Criteria", "Evidence"):
                        self.assertRegex(block, rf"(?m)^  - \*\*{field}:\*\* \S")
                    field = re.search(r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block)
                    refs = re.findall(rf"{code}-O\d+", field.group(1))
                    self.assertTrue(refs)
                    self.assertTrue(set(refs) <= set(outcomes))
                    for outcome in refs:
                        actual[outcome].add(identifier)
                self.assertEqual(set(actual), set(outcomes))
                table = re.findall(rf"(?m)^\| ({code}-O\d+) \| ([^|]+) \|$", source)
                self.assertEqual(len(table), len(outcomes))
                declared = {
                    outcome: set(re.findall(rf"{code}-AS\d+", refs))
                    for outcome, refs in table
                }
                self.assertEqual(declared, actual)
                totals[0] += len(outcomes)
                totals[1] += len(ids)
                if code in CORE:
                    core_totals[0] += len(outcomes)
                    core_totals[1] += len(ids)
        self.assertIn(
            f"**{core_totals[0]} learning outcomes and {core_totals[1]} "
            "required summative assessments**", self.catalog
        )
        self.assertIn(
            f"**{totals[0]} learning outcomes and {totals[1]} summative assessments**",
            self.catalog,
        )

    def test_successor_assessment_ids(self):
        ai1 = dict(assessment_blocks(self.sources["AI1"], "AI1"))
        ai3 = dict(assessment_blocks(self.sources["AI3"], "AI3"))
        self.assertNotIn("AI1-AS3", ai1)
        self.assertNotIn("AI3-AS1", ai3)
        self.assertIn("AI1-O14", ai1["AI1-AS6"])
        self.assertIn("AI3-O5", ai3["AI3-AS8"])
        for name, superseded in (("AI1", "AI1-AS3"), ("AI3", "AI3-AS1")):
            current = self.sources[name].split("### Course revision history", 1)[0]
            self.assertNotIn(superseded, current)

    def test_distinct_instructional_objectives_follow_preparation(self):
        pairs = (
            ("AI1", "Discovery rules and independent reference",
             "Frozen-rule confirmation and denominator checks"),
            ("AI3", "Weighted-route trace and uniform-cost guarantees",
             "Executable uniform-cost search"),
            ("AI10", "Disabled, adapted and merged prediction checks",
             "Adapter persistence and revision compatibility"),
            ("AI10", "Role-delimited instruction supervision and loss masks",
             "Packed-record isolation and attention boundaries"),
            ("AI11", "Finite context packing and evidence coverage",
             "Context trust boundaries and citation-key integrity"),
            ("AI15", "Stable Little's Law and worker capacity",
             "Bounded queue admission and overload backpressure"),
            ("AI15", "Retry budgets and idempotent reconciliation",
             "Transport acknowledgment versus committed effect"),
            ("AI18", "Range-ray geometry and unknown cells",
             "Independent log-odds occupancy updates"),
            ("AI18", "Sampled PID and actuator bounds",
             "Integral windup and bounded recovery"),
            ("AI19", "Backdoor identification and valid adjustment sets",
             "Identified g-formula and support failure"),
            ("AI20", "Training-label masks and graph visibility",
             "Topology leakage and independent negative cases"),
        )
        for code, first, second in pairs:
            with self.subTest(course=code, objective=first):
                modules = self.sources[code].split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1
                )[0]
                matching = [block for block in re.split(r"(?m)^### Module ", modules)
                            if f"**{first}**" in block]
                self.assertEqual(len(matching), 1)
                titles = re.findall(r"(?m)^\d+\. \*\*(.*?)\*\* — ", matching[0])
                self.assertIn(second, titles)
                self.assertEqual(titles.index(second), titles.index(first) + 1)

    def test_adapter_disabled_is_base_not_adapted_output(self):
        modules = self.sources["AI10"].split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        self.assertIn("disabled adapter against the unchanged base output Wx", modules)
        self.assertIn("enabled adapter against Wx+ΔWx", modules)
        self.assertIn("enabled output with the exactly merged float (W+ΔW)x", modules)
        self.assertIn("disabled and enabled outputs are not generally equal", modules)

    def test_core_workload_derived_from_course_metadata(self):
        weeks_low = weeks_high = hours_low = hours_high = 0
        for code in CORE:
            source = self.sources[code]
            duration = re.fullmatch(r"(\d+)–(\d+) weeks", metadata(source, "Duration"))
            weekly = re.search(r"(\d+)–(\d+) focused hours", metadata(source, "Expected workload"))
            self.assertIsNotNone(duration, code)
            self.assertIsNotNone(weekly, code)
            low, high = map(int, duration.groups())
            weekly_low, weekly_high = map(int, weekly.groups())
            self.assertLessEqual(low, high)
            self.assertLessEqual(weekly_low, weekly_high)
            weeks_low += low
            weeks_high += high
            hours_low += low * weekly_low
            hours_high += high * weekly_high
        self.assertIn(f"**{weeks_low}–{weeks_high} course-weeks**", self.catalog)
        self.assertIn(f"**{hours_low:,}–{hours_high:,} focused hours**", self.catalog)


if __name__ == "__main__":
    unittest.main()
