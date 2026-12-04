"""Program-wide checks for current SEC course contracts and public documentation.

Course sizes are derived from published sources, not prescribed quotas.
"""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEC = ROOT / "curriculum" / "SEC"
ROW = re.compile(
    r"(?m)^\| \[(SEC\d+)\]\((SEC\d+\.md)\) \| "
    r"([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$"
)


def read(path):
    return path.read_text(encoding="utf-8")


def meta(source, field):
    match = re.search(rf"(?m)^\*\*{field}:\*\* (.+)$", source)
    if match is None:
        raise AssertionError(f"Missing {field} metadata")
    return match.group(1)


class SECProgramConsistencyTests(unittest.TestCase):
    def test_current_catalog_matches_course_sources(self):
        rows = [
            tuple(cell.strip() for cell in match)
            for match in ROW.findall(read(SEC / "README.md"))
        ]
        codes = {row[0] for row in rows}
        files = {path.stem for path in SEC.glob("SEC[0-9]*.md")}
        self.assertEqual(len(rows), len(codes))
        self.assertEqual(codes, files)
        self.assertEqual(
            {row[0] for row in rows if row[-1] == chr(96) + "project" + chr(96)},
            {"SEC9"},
        )
        for code, filename, title, duration, shown_prereqs, kind in rows:
            with self.subTest(course=code):
                self.assertEqual(filename, code + ".md")
                source = read(SEC / filename)
                self.assertEqual(source.splitlines()[0], f"# {code} — {title}")
                self.assertEqual(meta(source, "Type"), kind)
                self.assertEqual(meta(source, "Duration"), duration)
                self.assertEqual(meta(source, "Status"), chr(96) + "draft" + chr(96))
                self.assertEqual(
                    meta(source, "Specification"), chr(96) + "v0.2.0" + chr(96)
                )
                linked = re.findall(
                    r"\[([A-Z]+\d+)\]\([^)]*\)",
                    meta(source, "Prerequisites"),
                )
                self.assertEqual(
                    linked, re.findall(r"[A-Z]+\d+", shown_prereqs)
                )
                self.assertNotIn("legacy", source.lower())

    def test_all_outcomes_are_taught_and_summatively_assessed(self):
        for path in sorted(SEC.glob("SEC[0-9]*.md")):
            source = read(path)
            code = path.stem
            with self.subTest(course=code):
                outcomes, tail = source.split(
                    "\n## Learning outcomes\n", 1
                )[1].split("\n## Modules\n", 1)
                modules, assessments = tail.split(
                    "\n## Completion requirements\n", 1
                )
                declared = re.findall(
                    rf"(?m)^- \*\*({code}-O\d+):\*\*", outcomes
                )
                self.assertTrue(declared)
                self.assertEqual(len(declared), len(set(declared)))
                known = set(declared)
                headings = list(re.finditer(
                    r"(?m)^### Module (\d+) — ", modules
                ))
                self.assertTrue(headings)
                self.assertEqual(
                    [int(m.group(1)) for m in headings],
                    list(range(1, len(headings) + 1)),
                )
                taught = set()
                for index, start in enumerate(headings):
                    end = (
                        headings[index + 1].start()
                        if index + 1 < len(headings)
                        else len(modules)
                    )
                    block = modules[start.start():end]
                    self.assertIn("#### Outcomes", block)
                    self.assertIn("#### Lessons", block)
                    mapping, lesson_source = block.split("#### Lessons", 1)
                    refs = re.findall(
                        rf"(?m)^- ({code}-O\d+)$", mapping
                    )
                    self.assertTrue(refs)
                    self.assertEqual(len(refs), len(set(refs)))
                    self.assertTrue(set(refs) <= known)
                    taught.update(refs)
                    numbers = [
                        int(x) for x in re.findall(
                            r"(?m)^(\d+)\. \*\*", lesson_source
                        )
                    ]
                    self.assertTrue(numbers)
                    self.assertEqual(
                        numbers, list(range(1, len(numbers) + 1))
                    )
                self.assertEqual(taught, known)

                blocks = re.split(
                    rf"(?=^- \*\*{code}-AS\d+\*\* — )",
                    assessments, flags=re.M,
                )[1:]
                self.assertTrue(blocks)
                seen = set()
                evaluated = set()
                for block in blocks:
                    head = re.match(rf"- \*\*({code}-AS\d+)\*\*", block)
                    self.assertIsNotNone(head)
                    self.assertNotIn(head.group(1), seen)
                    seen.add(head.group(1))
                    for field in ("Outcomes", "Work", "Criteria", "Evidence"):
                        self.assertRegex(
                            block, rf"(?m)^  - \*\*{field}:\*\* \S"
                        )
                    line = re.search(
                        r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
                    )
                    self.assertIsNotNone(line)
                    refs = set(re.findall(
                        rf"{code}-O\d+", line.group(1)
                    ))
                    self.assertTrue(refs)
                    self.assertTrue(refs <= known)
                    evaluated.update(refs)
                self.assertEqual(evaluated, known)


    def test_catalog_assessment_ownership_and_workload(self):
        catalog = read(SEC / "README.md")
        rows = ROW.findall(catalog)
        order = tuple(row[0] for row in rows)
        self.assertEqual(order, (
            "SEC1", "SEC2", "SEC3", "SEC4", "SEC5", "SEC6", "SEC7", "SEC8",
            "SEC10", "SEC11", "SEC12", "SEC13", "SEC14", "SEC9",
        ))
        owners = re.findall(
            r"(?m)^\| [^|\n]+ \| \[(SEC\d+)\]\(\1\.md\) \| ([^|]+) \|$",
            catalog,
        )
        self.assertEqual(tuple(code for code, _ in owners), order)
        owner_map = dict(owners)
        outcomes = assessments = 0
        weeks_low = weeks_high = hours_low = hours_high = 0
        for code in order:
            with self.subTest(course=code):
                source = read(SEC / f"{code}.md")
                ids = re.findall(rf"(?m)^- \*\*({code}-AS\d+)\*\* — ", source)
                self.assertTrue(ids)
                self.assertEqual(len(ids), len(set(ids)))
                self.assertEqual(
                    re.findall(r"SEC\d+-AS\d+", owner_map[code]), ids
                )
                outcomes += len(re.findall(
                    rf"(?m)^- \*\*{code}-O\d+:\*\*", source
                ))
                assessments += len(ids)
                duration = re.fullmatch(r"(\d+)–(\d+) weeks", meta(source, "Duration"))
                weekly = re.search(r"(\d+)–(\d+) focused hours", meta(source, "Expected workload"))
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
        self.assertIn(
            f"**{outcomes} learning outcomes and {assessments} "
            "required summative assessments**", catalog
        )
        self.assertIn(f"**{weeks_low}–{weeks_high} course-weeks**", catalog)
        self.assertIn(f"**{hours_low:,}–{hours_high:,} focused hours**", catalog)
        app = read(ROOT / "curriculum" / "APP" / "APP1.md")
        app_duration = re.fullmatch(r"(\d+)–(\d+) weeks", meta(app, "Duration"))
        app_weekly = re.search(r"(\d+)–(\d+) focused hours", meta(app, "Expected workload"))
        self.assertIsNotNone(app_duration)
        self.assertIsNotNone(app_weekly)
        app_low, app_high = map(int, app_duration.groups())
        app_hours_low, app_hours_high = map(int, app_weekly.groups())
        sef = read(ROOT / "curriculum" / "SEF" / "README.md")
        sef_weeks = re.search(r"\*\*(\d+)–(\d+) course-weeks\*\*", sef)
        sef_hours = re.search(r"\*\*([\d,]+)–([\d,]+) focused hours\*\*", sef)
        self.assertIsNotNone(sef_weeks)
        self.assertIsNotNone(sef_hours)
        sef_low, sef_high = map(int, sef_weeks.groups())
        sef_hours_low, sef_hours_high = (int(x.replace(",", "")) for x in sef_hours.groups())
        self.assertIn(
            f"**{weeks_low + app_low + sef_low}–"
            f"{weeks_high + app_high + sef_high} course-weeks**", catalog
        )
        self.assertIn(
            f"**{hours_low + app_low * app_hours_low + sef_hours_low:,}–"
            f"{hours_high + app_high * app_hours_high + sef_hours_high:,} focused hours**",
            catalog,
        )


    def test_distinct_instructional_objectives_follow_preparation(self):
        pairs = (
            ("SEC1", "Treatments, owners and residual exposure",
             "Legitimate access and accessible recovery"),
            ("SEC2", "Authorized targets and controlled fixtures",
             "Independent security oracles"),
            ("SEC2", "Independent security oracles",
             "Read a functioning service before attacking it"),
            ("SEC2", "Permitted WebSocket baseline",
             "WebSocket session and subscription authority"),
            ("SEC2", "Relational keys and independent protected-state expectations",
             "SQL structure versus parameter values"),
            ("SEC3", "Instrumented harness preflight",
             "Coverage-guided inputs and minimized failures"),
            ("SEC4", "Ingress, egress and management-plane choices",
             "Link attachment and routed isolation evidence"),
            ("SEC5", "Vetted AEAD library setup and known-answer preflight",
             "Real AEAD library behavior"),
            ("SEC5", "Random nonce collision reasoning",
             "Nonce uniqueness, restart and multi-writer hazards"),
            ("SEC6", "Safe policy and release rollback",
             "Queued promotion and uncertain release state"),
            ("SEC8", "Training, inference, retrieval and trusted action",
             "What is and is not an AI trust boundary"),
            ("SEC8", "Corpus and metadata poisoning",
             "Training, corpus and inference evidence distinctions"),
            ("SEC10", "Recovery can downgrade a strong login",
             "Accessible recovery without weaker verification"),
            ("SEC13", "Where authority crosses the real system",
             "Deferred work, cancellation and effect acknowledgment"),
            ("SEC13", "Delivery histories and consistency boundaries",
             "Duplicate, replayed and reordered work"),
            ("SEC14", "Data subject, purpose and lineage identity",
             "Record relationships and independent copy-state expectations"),
            ("SEC14", "Record relationships and independent copy-state expectations",
             "Atomicity and partial propagation"),
            ("SEC14", "Rights and exceptions without legal overclaim",
             "Accessible subject-request status and escalation"),
        )
        for code, first, second in pairs:
            with self.subTest(course=code, objective=first):
                source = read(SEC / f"{code}.md")
                modules = source.split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1
                )[0]
                matching = [block for block in re.split(r"(?m)^### Module ", modules)
                            if f"**{first}**" in block]
                self.assertEqual(len(matching), 1)
                titles = re.findall(r"(?m)^\d+\. \*\*(.*?)\*\* — ", matching[0])
                self.assertIn(second, titles)
                self.assertEqual(titles.index(second), titles.index(first) + 1)

    def test_capstone_and_documentation_are_current(self):
        catalog = read(SEC / "README.md")
        index = read(ROOT / "curriculum" / "README.md")
        root = read(ROOT / "README.md")
        inventory = read(ROOT / "curriculum" / "INVENTORY.md")
        ai = read(ROOT / "curriculum" / "AI" / "README.md")
        capstone = read(SEC / "SEC9.md")
        self.assertIn("before admission to SEC9", catalog)
        self.assertIn("individual technical defense", catalog)
        self.assertIn("all thirteen predecessor courses", capstone)
        self.assertIn("two actual authority/enforcement layers", capstone)
        self.assertIn("65 core, 11 electives", index)
        self.assertIn("16 core, 4 electives", index)
        self.assertIn("14 core", index)
        self.assertIn("AI1–AI16 are required", ai)
        self.assertIn("AI17–AI20 are optional specializations", ai)
        self.assertIn("[SEC](curriculum/SEC/README.md)", root)
        self.assertIn("capstone", root)
        self.assertIn("# Curriculum inventory", inventory)
        for name, source in (
            ("SEC catalog", catalog),
            ("curriculum index", index),
            ("repository README", root),
            ("inventory guide", inventory),
        ):
            with self.subTest(document=name):
                self.assertNotIn("legacy", source.lower())
                self.assertNotIn("draft outlines", source.lower())
                self.assertNotIn("migration target", source.lower())


if __name__ == "__main__":
    unittest.main()
