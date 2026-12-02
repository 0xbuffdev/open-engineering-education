"""Regressions for the current APP program and graduation contract."""

from pathlib import Path
import re
import sys
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "curriculum" / "APP"
sys.path.insert(0, str(ROOT / "scripts"))
from app_catalog import prerequisite_codes, read_app_catalog  # noqa: E402

TICK = chr(96)


def read(path):
    return path.read_text(encoding="utf-8")


def metadata(source, key):
    found = re.search(rf"(?m)^\*\*{re.escape(key)}:\*\* (.+)$", source)
    if found is None:
        raise AssertionError(f"Missing {key} metadata")
    return found.group(1)


def assessments(source, code):
    section = source.split("\n## Completion requirements\n", 1)[1]
    matches = list(re.finditer(
        rf"(?m)^- \*\*({re.escape(code)}-AS\d+)\*\* ", section
    ))
    return [
        (match.group(1), section[match.start():
         matches[i + 1].start() if i + 1 < len(matches) else len(section)])
        for i, match in enumerate(matches)
    ]


class APPProgramConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = read(APP / "README.md")
        cls.entries, errors = read_app_catalog(APP / "README.md")
        assert not errors, errors
        cls.by_code = {entry.code: entry for entry in cls.entries}

    def test_catalog_matches_current_course_metadata_and_order(self):
        self.assertEqual(
            {entry.code for entry in self.entries},
            {f"APP{i}" for i in range(1, 22)},
        )
        self.assertEqual(
            sum(entry.classification == "core" for entry in self.entries), 14
        )
        self.assertEqual(
            sum(entry.classification == "elective" for entry in self.entries), 7
        )
        seen = set()
        for entry in self.entries:
            with self.subTest(course=entry.code):
                course = read(APP / f"{entry.code}.md")
                self.assertEqual(
                    course.splitlines()[0], f"# {entry.code} — {entry.title}"
                )
                self.assertEqual(metadata(course, "Duration"), entry.duration)
                self.assertEqual(metadata(course, "Type"),
                                 f"{TICK}{entry.kind}{TICK}")
                self.assertEqual(metadata(course, "Status"),
                                 f"{TICK}draft{TICK}")
                self.assertEqual(metadata(course, "Specification"),
                                 f"{TICK}v0.2.0{TICK}")
                if entry.classification == "elective":
                    self.assertEqual(
                        metadata(course, "Classification"),
                        f"{TICK}elective{TICK}",
                    )
                actual = set(prerequisite_codes(
                    metadata(course, "Prerequisites")
                ))
                declared = set(prerequisite_codes(entry.prerequisites))
                self.assertEqual(actual, declared)
                self.assertTrue(actual.issubset(seen))
                if entry.classification == "core":
                    self.assertFalse(any(
                        self.by_code[dep].classification == "elective"
                        for dep in actual
                    ))
                seen.add(entry.code)
        for code in ("APP1", "APP4", "APP18"):
            self.assertIn(
                "SEF10", metadata(read(APP / f"{code}.md"), "Prerequisites")
            )

    def test_every_outcome_is_taught_and_has_required_evidence(self):
        for entry in self.entries:
            code = entry.code
            with self.subTest(course=code):
                source = read(APP / f"{code}.md")
                outcomes = re.findall(
                    rf"(?m)^- \*\*({re.escape(code)}-O\d+):\*\*", source
                )
                self.assertTrue(outcomes)
                self.assertEqual(
                    outcomes,
                    [f"{code}-O{i}" for i in range(1, len(outcomes) + 1)],
                )
                known = set(outcomes)
                module_text = source.split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1
                )[0]
                starts = list(re.finditer(r"(?m)^### Module (\d+) — ", module_text))
                self.assertTrue(starts)
                self.assertEqual(
                    [int(m.group(1)) for m in starts],
                    list(range(1, len(starts) + 1)),
                )
                taught = set()
                for i, start in enumerate(starts):
                    end = starts[i + 1].start() if i + 1 < len(starts) else len(module_text)
                    block = module_text[start.start():end]
                    self.assertEqual(block.count("#### Outcomes"), 1)
                    self.assertEqual(block.count("#### Lessons"), 1)
                    targets, lesson_text = block.split("#### Lessons", 1)
                    ids = re.findall(
                        rf"(?m)^- ({re.escape(code)}-O\d+)$", targets
                    )
                    self.assertTrue(ids)
                    self.assertEqual(len(ids), len(set(ids)))
                    self.assertTrue(set(ids).issubset(known))
                    taught.update(ids)
                    lessons = [
                        int(v) for v in re.findall(
                            r"(?m)^(\d+)\. ", lesson_text
                        )
                    ]
                    self.assertTrue(lessons)
                    self.assertEqual(lessons, list(range(1, len(lessons) + 1)))
                self.assertEqual(taught, known)
                required = assessments(source, code)
                self.assertTrue(required)
                expected = (
                    ["APP8-AS1", "APP8-AS2", "APP8-AS3", "APP8-AS4",
                     "APP8-AS5", "APP8-AS8", "APP8-AS7"]
                    if code == "APP8" else
                    ["APP4-AS7", "APP4-AS2", "APP4-AS3", "APP4-AS4",
                     "APP4-AS5", "APP4-AS6"]
                    if code == "APP4" else
                    ["APP20-AS1", "APP20-AS2", "APP20-AS3", "APP20-AS4",
                     "APP20-AS7", "APP20-AS6"]
                    if code == "APP20" else
                    ["APP2-AS1", "APP2-AS2", "APP2-AS3", "APP2-AS7",
                     "APP2-AS5", "APP2-AS6"]
                    if code == "APP2" else
                    ["APP16-AS1", "APP16-AS2", "APP16-AS3", "APP16-AS4",
                     "APP16-AS8", "APP16-AS6", "APP16-AS7"]
                    if code == "APP16" else
                    ["APP14-AS1", "APP14-AS2", "APP14-AS3", "APP14-AS4",
                     "APP14-AS5", "APP14-AS8", "APP14-AS7"]
                    if code == "APP14" else
                    [f"{code}-AS{i}" for i in range(1, len(required) + 1)]
                )
                self.assertEqual([aid for aid, _ in required], expected)
                measured = set()
                for aid, block in required:
                    for name in ("Outcomes", "Work", "Criteria", "Evidence"):
                        self.assertRegex(
                            block,
                            rf"(?m)^  - (?:\*\*)?{name}:(?:\*\*)? \S",
                            f"{aid}: missing {name.lower()}",
                        )
                    line = re.search(
                        r"(?m)^  - (?:\*\*)?Outcomes:(?:\*\*)? (.+)$",
                        block,
                    )
                    self.assertIsNotNone(line, aid)
                    ids = set(re.findall(
                        rf"{re.escape(code)}-O\d+", line.group(1)
                    ))
                    self.assertTrue(ids, aid)
                    self.assertTrue(ids.issubset(known), aid)
                    measured.update(ids)
                self.assertEqual(measured, known)

    def test_app14_network_preparation_contract(self):
        source = read(APP / "APP14.md")
        blocks = dict(assessments(source, "APP14"))
        self.assertEqual(list(blocks), [
            "APP14-AS1", "APP14-AS2", "APP14-AS3", "APP14-AS4",
            "APP14-AS5", "APP14-AS8", "APP14-AS7",
        ])
        self.assertEqual(source.count("APP14-AS6"), 1)
        self.assertIn("historical APP14-AS6 with APP14-AS8", source)
        self.assertNotIn("AS1–AS6", source)
        self.assertIn(
            "APP14-AS1–AS5 and APP14-AS8", blocks["APP14-AS7"]
        )
        self.assertIn("no SYS/SEC enrollment or credential is required", source)
        self.assertIn("not a separate entrance exam or assessment", source)
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", source)), 13)
        module_text = source.split("## Modules", 1)[1].split(
            "## Completion requirements", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 96)
        for number, title in (
            (3, "5. **Forwarding, segmentation and application trust**"),
            (12, "6. **Programmable forwarding and rule failure**"),
            (12, "7. **Compare transport and edge placement**"),
        ):
            module = module_text.split(f"### Module {number} — ", 1)[1].split(
                f"### Module {number + 1} — ", 1
            )[0]
            self.assertIn("- APP14-O18", module.split("#### Lessons")[0])
            self.assertIn(title, module)
        self.assertEqual(
            prerequisite_codes(metadata(source, "Prerequisites")),
            ["APP3", "APP7"],
        )
        self.assertEqual(metadata(source, "Classification"), f"{TICK}elective{TICK}")
        block = blocks["APP14-AS8"]
        self.assertEqual(
            re.findall(r"APP14-O\d+", re.search(
                r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
            ).group(1)),
            ["APP14-O1", "APP14-O9", "APP14-O10", "APP14-O13",
             "APP14-O14", "APP14-O15", "APP14-O18"],
        )
        required = {
            "Work": (
                "actual** task-complete local gateway/cache/request/byte/resource measurements",
                "hypothetical traffic, region, privacy, vendor lock-in",
                "prior APP1 address/routing/transport evidence",
                "at least two logical zones", "overlapping prefixes",
                "allowed/denied flow matrix", "longest-prefix selection",
                "return path assumptions", "rerun the relevant cases",
                "deterministic executable packet-path model",
                "actual network enforcement from model observations",
                "forbidden direct-origin and cross-zone flows",
                "missing route or overly broad rule",
                "actual local AS1/AS3/AS5 protocol framing",
                "TLS trust termination", "gateway/origin failure evidence",
                "a proxy 403 does not establish a packet drop",
                "static forwarding configuration", "SDN-style programmable data-plane",
                "desired policy separately from forwarding rules",
                "stale/partial rule application", "loss of controller availability",
                "rule precedence and safe recovery",
                "not OpenFlow or production SDN implementation",
                "HTTP/2 over TCP versus HTTP/3 over QUIC",
                "local gateway versus CDN/edge placement",
                "protocol negotiation and interoperability",
                "actual AS4 measurements", "documented or modeled, not measured",
                "plausible changed constraint",
                "No additional global CDN, HTTP/3 deployment",
            ),
            "Criteria": (
                "not fabricated measured POP latency or legal compliance",
                "preserves origin-held object authorization",
                "independently predicts and verifies",
                "distinguishes forwarding from gateway authorization",
                "control-plane fault", "inspectable before/after behavior",
                "cannot be replaced by a model",
                "latency, reliability, isolation and interoperability",
                "unexecuted alternatives", "simpler static configuration",
                "No model, diagram or local HTTP trace",
                "All preceding AS6 economic",
            ),
            "Evidence": (
                "Topology and alternatives matrix", "budget assumptions",
                "prior preparation evidence references",
                "route/subnet/policy matrix",
                "independent expected path outcomes",
                "versioned executable model or local configuration",
                "changed-policy before/after regression",
                "control/data-plane distinction",
                "real AS1/AS3/AS4/AS5 observations",
                "evidence-provenance labels", "No additional summative submission",
            ),
        }
        for name, phrases in required.items():
            clause = re.search(rf"(?m)^  - \*\*{name}:\*\* (.+)$", block).group(1)
            for phrase in phrases:
                with self.subTest(clause=name, phrase=phrase):
                    self.assertIn(phrase, clause)

    def test_app16_bounded_autoscaling_contract(self):
        source = read(APP / "APP16.md")
        blocks = dict(assessments(source, "APP16"))
        self.assertEqual(list(blocks), [
            "APP16-AS1", "APP16-AS2", "APP16-AS3", "APP16-AS4",
            "APP16-AS8", "APP16-AS6", "APP16-AS7",
        ])
        self.assertEqual(source.count("APP16-AS5"), 1)
        self.assertIn("historical APP16-AS5 with APP16-AS8", source)
        self.assertNotIn("AS1–AS6", source)
        self.assertIn(
            "APP16-AS1–AS4, APP16-AS8 and APP16-AS6",
            blocks["APP16-AS7"],
        )
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", source)), 11)
        module_text = source.split("## Modules", 1)[1].split(
            "## Completion requirements", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 83)
        for number, title in (
            (5, "7. **Bounded capacity policy and ownership**"),
            (8, "8. **Observe, reconcile and recover an autoscaling loop**"),
        ):
            module = module_text.split(f"### Module {number} — ", 1)[1].split(
                f"### Module {number + 1} — ", 1
            )[0]
            self.assertIn("- APP16-O18", module.split("#### Lessons")[0])
            self.assertIn(title, module)
        self.assertEqual(
            prerequisite_codes(metadata(source, "Prerequisites")),
            ["APP6", "APP7"],
        )
        self.assertEqual(metadata(source, "Classification"), f"{TICK}elective{TICK}")
        block = blocks["APP16-AS8"]
        self.assertEqual(
            re.findall(r"APP16-O\d+", re.search(
                r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
            ).group(1)),
            ["APP16-O6", "APP16-O7", "APP16-O8", "APP16-O13", "APP16-O18"],
        )
        required = {
            "Work": (
                "eligible truly usable service requests",
                "failed scoped finalizer/cleanup",
                "app-health failure", "operator runbook",
                "independently specified expected task results",
                "same immutable tested service artifact",
                "pending starts and draining instances",
                "actual demand/pressure signal", "sample time and validity",
                "maximum change rate", "stabilization window",
                "total resource/connection allowance", "pause/manual override",
                "actual execution boundary", "revoked or stale policy updates",
                "recreate a retired service", "real ready-service probes",
                "bound draining/termination", "stale/missing/invalid samples",
                "actual resource effect but before status update",
                "automatic scale-up and scale-down",
                "unsafe scale-down or unbounded scale-up",
                "without duplicate replicas or cross-consumer changes",
                "in-flight request during scale-down",
                "failing-before/passing-after autoscaling regression",
                "original distinct platform fault and failed finalizer",
                "same bounded arrival schedule", "repeated runs and variation",
                "resource-hours or instance-seconds",
                "fixed capacity may be the better operational choice",
            ),
            "Criteria": (
                "Crash or failed cleanup cannot silently abandon or duplicate resources",
                "never claims measured organization/production uptime",
                "not just a predicted count", "readiness/draining",
                "unchanged other-consumer resources", "no duplicates after restart",
                "current authorization or resource limits",
                "compared under matched conditions", "shared bottlenecks",
                "All preceding platform incident, SLO, fault, cleanup and runbook",
            ),
            "Evidence": (
                "actual killed worker/cleanup inventory",
                "versioned autoscaling policy/controller",
                "independent expected-result and resource/authority limits",
                "metric/desired/ready/draining and actual inventory traces",
                "matched fixed/automatic run results",
                "stale/missing signal and restart/override/retirement regression",
                "both-consumer isolation and resource-time calculation",
                "operator pause/recovery path", "No separate summative submission",
            ),
        }
        for name, phrases in required.items():
            clause = re.search(rf"(?m)^  - \*\*{name}:\*\* (.+)$", block).group(1)
            for phrase in phrases:
                with self.subTest(clause=name, phrase=phrase):
                    self.assertIn(phrase, clause)

    def test_app2_internationalization_contract(self):
        source = read(APP / "APP2.md")
        blocks = dict(assessments(source, "APP2"))
        self.assertEqual(list(blocks), [
            "APP2-AS1", "APP2-AS2", "APP2-AS3", "APP2-AS7",
            "APP2-AS5", "APP2-AS6",
        ])
        self.assertEqual(source.count("APP2-AS4"), 1)
        self.assertIn("historical APP2-AS4 with APP2-AS7", source)
        self.assertNotIn("AS1–AS5", source)
        self.assertIn("APP2-AS1–AS3, APP2-AS7 and APP2-AS5", blocks["APP2-AS6"])
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", source)), 12)
        module_text = source.split("## Modules", 1)[1].split(
            "## Completion requirements", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 69)
        module = source.split("### Module 11 — ", 1)[1].split(
            "### Module 12 — ", 1
        )[0]
        self.assertIn("- APP2-O15", module.split("#### Lessons")[0])
        self.assertIn("5. **Locale choice and canonical values**", module)
        self.assertIn("6. **Plural-aware messages**", module)
        self.assertIn("7. **Language, direction and inclusive presentation**", module)
        self.assertIn("reduced-motion/contrast preferences", module)
        self.assertEqual(
            prerequisite_codes(metadata(source, "Prerequisites")),
            ["APP17", "APP19"],
        )
        self.assertEqual(metadata(source, "Classification"), f"{TICK}core{TICK}")
        block = blocks["APP2-AS7"]
        self.assertEqual(
            re.findall(r"APP2-O\d+", re.search(
                r"(?m)^  - Outcomes: (.+)$", block
            ).group(1)),
            ["APP2-O1", "APP2-O2", "APP2-O5", "APP2-O9",
             "APP2-O10", "APP2-O11", "APP2-O12", "APP2-O15"],
        )
        required = {
            "Work": (
                "reflow near 320 CSS pixels", "200% text resize",
                "at least two supported locales", "one RTL locale",
                "missing message keys or variants", "Intl.NumberFormat",
                "Intl.DateTimeFormat", "Intl.PluralRules",
                "calendar date and an instant", "Do not convert currencies",
                "complete message templates", "safe typed placeholder substitution",
                "0, 1, 2", "not general localized parsers",
                "without changing domain values", "losing a draft",
                "mixed-direction isolation", "keyboard operation and focus",
                "Inject an actual defect", "resolved locales/options",
                "do not claim native-speaker evaluation",
            ),
            "Criteria": (
                "context-appropriate", "server authorization",
                "reduced motion does not erase status information",
                "same independently specified task",
                "canonical values", "unsupported locale preferences",
                "cannot introduce executable markup",
                "observable before/after evidence", "runtime/locale-data version",
                "All preceding accessibility, usability and browser security criteria",
            ),
            "Evidence": (
                "DOM/security regression tests", "versioned catalog/fixture",
                "independent task and invariant matrix", "number/date/plural observations",
                "keyboard/focus/status traces", "resolved locale/options",
                "translation-provenance", "No additional summative submission",
            ),
        }
        for name, phrases in required.items():
            clause = re.search(rf"(?m)^  - {name}: (.+)$", block).group(1)
            for phrase in phrases:
                with self.subTest(clause=name, phrase=phrase):
                    self.assertIn(phrase, clause)

    def test_app4_comparative_storage_contract(self):
        source = read(APP / "APP4.md")
        blocks = dict(assessments(source, "APP4"))
        self.assertEqual(list(blocks), [
            "APP4-AS7", "APP4-AS2", "APP4-AS3", "APP4-AS4",
            "APP4-AS5", "APP4-AS6",
        ])
        self.assertEqual(source.count("APP4-AS1"), 1)
        self.assertNotIn("AS1–AS5", source)
        self.assertIn("historical APP4-AS1 with APP4-AS7", source)
        self.assertIn("missing AS7 or AS2–AS5 evidence", blocks["APP4-AS6"])
        self.assertIn("two **actual local PostgreSQL sessions**", blocks["APP4-AS4"])
        self.assertIn("separate clean target", blocks["APP4-AS5"])
        module = source.split("### Module 2 — ", 1)[1].split(
            "### Module 3 — ", 1
        )[0]
        self.assertIn("- APP4-O13", module)
        self.assertIn("6. **Represent one workload in different data models**", module)
        self.assertIn("7. **Choose a data model from the workload**", module)
        block = blocks["APP4-AS7"]
        self.assertEqual(
            re.findall(r"APP4-O\d+", re.search(
                r"(?m)^  - Outcomes: (.+)$", block
            ).group(1)),
            ["APP4-O1", "APP4-O2", "APP4-O3", "APP4-O5", "APP4-O13"],
        )
        required = {
            "Work": (
                "normalized relational schema", "identity lookup",
                "relationship query", "time-window question",
                "relational tables, documents, key-value entries",
                "nodes/edges and timestamped facts", "actual SQL results",
                "authoritative data", "authorization, failure and recovery",
                "No requirement to implement or deploy alternative engines",
            ),
            "Criteria": (
                "independently specified workload and expected results",
                "invalid/conflicting update", "one contrasting model",
                "preceding relational criteria", "version-specific engine claims",
                "A justified relational-only choice can pass",
            ),
            "Evidence": (
                "independent expected-result/invariant table", "actual SQL evidence",
                "contrasting trace", "label every unexecuted alternative",
                "No separate summative submission",
            ),
        }
        for name, phrases in required.items():
            clause = re.search(rf"(?m)^  - {name}: (.+)$", block).group(1)
            for phrase in phrases:
                with self.subTest(clause=name, phrase=phrase):
                    self.assertIn(phrase, clause)

    def test_app20_rendering_architecture_contract(self):
        source = read(APP / "APP20.md")
        blocks = dict(assessments(source, "APP20"))
        self.assertEqual(list(blocks), [
            "APP20-AS1", "APP20-AS2", "APP20-AS3", "APP20-AS4",
            "APP20-AS7", "APP20-AS6",
        ])
        self.assertEqual(source.count("APP20-AS5"), 1)
        self.assertIn("historical APP20-AS5 with APP20-AS7", source)
        self.assertNotIn("AS1–AS5", source)
        self.assertIn("APP20-AS1–AS4 or APP20-AS7 decision", blocks["APP20-AS6"])
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", source)), 13)
        module_text = source.split("## Modules", 1)[1].split(
            "## Completion requirements", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 77)
        for number in (1, 12):
            module = source.split(f"### Module {number} — ", 1)[1].split(
                f"### Module {number + 1} — ", 1
            )[0]
            self.assertIn("- APP20-O17", module.split("#### Lessons")[0])
        self.assertEqual(
            prerequisite_codes(metadata(source, "Prerequisites")), ["APP2"]
        )
        self.assertEqual(metadata(source, "Classification"), f"{TICK}core{TICK}")
        self.assertEqual(metadata(read(APP / "APP10.md"), "Classification"),
                         f"{TICK}elective{TICK}")
        block = blocks["APP20-AS7"]
        self.assertEqual(
            re.findall(r"APP20-O\d+", re.search(
                r"(?m)^  - Outcomes: (.+)$", block
            ).group(1)),
            ["APP20-O3", "APP20-O4", "APP20-O6", "APP20-O7",
             "APP20-O8", "APP20-O10", "APP20-O13", "APP20-O14",
             "APP20-O15", "APP20-O17"],
        )
        required = {
            "Work": (
                "one user-visible measured bottleneck", "React Profiler",
                "Rerun functional, stale-data, keyboard/focus and error-path tests",
                "independent expected content", "build-time generated static HTML",
                "client-rendered shell", "request-time generated React HTML",
                "compatible hydratable HTML API", "initial HTTP HTML before scripts",
                "transferred HTML/JavaScript bytes", "verified usable interaction",
                "at least three comparable runs per variant", "script disabled or delayed",
                "deliberate server/client initial-data mismatch", "restore matching state",
                "keyboard navigation and focus", "must not be shared via a public cache",
                "no APP21/APP3 prerequisite",
            ),
            "Criteria": (
                "render count alone is not a pass",
                "same independently specified task and data",
                "visible content from usable interaction",
                "observed mismatch and correction", "script failure or delayed activation",
                "actual reproducible local artifacts", "authorization and private data",
                "A justified client-only choice can pass",
                "Do not infer production latency",
            ),
            "Evidence": (
                "profiling environment and repeated trace summary",
                "independent expected results", "initial response and network evidence",
                "repeated measurements with environment and variation",
                "mismatch before/after evidence", "cache/privacy/freshness reasoning",
                "unexecuted alternatives", "No additional summative submission",
            ),
        }
        for name, phrases in required.items():
            clause = re.search(rf"(?m)^  - {name}: (.+)$", block).group(1)
            for phrase in phrases:
                with self.subTest(clause=name, phrase=phrase):
                    self.assertIn(phrase, clause)

    def test_app8_capability_lifecycle_contract(self):
        source = read(APP / "APP8.md")
        blocks = dict(assessments(source, "APP8"))
        self.assertNotIn("APP8-AS6", blocks)
        self.assertEqual(len(blocks), 7)
        self.assertEqual(
            re.findall(r"APP8-O\d+", re.search(
                r"(?m)^  - Outcomes: (.+)$", blocks["APP8-AS8"]
            ).group(1)),
            ["APP8-O1", "APP8-O3", "APP8-O5", "APP8-O8",
             "APP8-O10", "APP8-O11", "APP8-O14", "APP8-O15"],
        )
        self.assertEqual(source.count("APP8-AS6"), 1)
        self.assertNotIn("AS1–AS6", source)
        self.assertIn("historical APP8-AS6 with APP8-AS8", source)
        self.assertIn("AS1–AS5 and AS8 artifacts", blocks["APP8-AS7"])
        self.assertIn("run old/new API", blocks["APP8-AS5"])
        module = source.split("### Module 14 — ", 1)[1].split(
            "### Module 15 — ", 1
        )[0]
        self.assertLess(module.index("Engineering, Availability and Support Burden"),
                        module.index("Build, adopt or combine"))
        self.assertLess(module.index("Build, adopt or combine"),
                        module.index("Sensitivity Table"))
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module)), 8)
        self.assertLess(module.index("Build, adopt or combine"),
                        module.index("Capability failure, replacement and retirement"))
        self.assertLess(module.index("Capability failure, replacement and retirement"),
                        module.index("Sensitivity Table"))
        self.assertIn("APP8-O14", module)

    def test_app8_capability_lifecycle_evidence_is_required(self):
        source = read(APP / "APP8.md")
        block = dict(assessments(source, "APP8"))["APP8-AS8"]
        required = {
            "Work": (
                "Compare a feasible internal implementation",
                "existing reusable or externally supplied option",
                "acquisition/integration", "switching or retirement effort",
                "Assign responsibility for upgrades, incidents, data and access control",
                "revisit trigger", "No second implementation, paid account",
            ),
            "Criteria": (
                "Both options address the same bounded capability",
                "actual, documented and modeled evidence",
                "safe rollback or forward-repair limits",
                "unexecuted migrations presented as observed",
                "Security/privacy tests cover tenant authorization",
            ),
            "Evidence": (
                "capability/options matrix", "source/version and licensing/support",
                "ownership and lifecycle/exit assumptions",
                "Mark unexecuted alternatives", "No separate summative submission",
            ),
        }
        def missing(clause, phrases):
            return [phrase for phrase in phrases if phrase not in clause]

        for name, phrases in required.items():
            clause = re.search(rf"(?m)^  - {name}: (.+)$", block).group(1)
            self.assertEqual(missing(clause, phrases), [])
            for phrase in phrases:
                with self.subTest(clause=name, removed=phrase):
                    self.assertIn(phrase, missing(clause.replace(phrase, ""), phrases))

    def test_mobile_bridge_and_rendering_instructional_order(self):
        mobile = read(APP / "APP13.md").split(
            "### Module 1 — ", 1
        )[1].split("### Module 2 — ", 1)[0]
        for number, title in enumerate((
            "Bridge: semantic web controls",
            "Bridge: responsive layout",
            "Bridge: typed DOM interactions",
            "Bridge: asynchronous API feedback",
        ), 7):
            self.assertIn(f"{number}. **{title}**", mobile)
        self.assertIn("not a separate required submission", mobile)
        react = read(APP / "APP20.md").split(
            "### Module 12 — ", 1
        )[1].split("### Module 13 — ", 1)[0]
        self.assertIn("6. **Before/After Correctness and Accessibility**", react)
        self.assertIn("7. **Rendering Architecture and Activation Trade-offs**", react)
        self.assertIn("not a separate full-stack application", react)

    def test_capstone_entry_is_separate_from_graduation_evidence(self):
        required_core = {
            entry.code for entry in self.entries
            if entry.classification == "core" and entry.code != "APP9"
        }
        electives = {
            entry.code for entry in self.entries
            if entry.classification == "elective"
        }
        capstone = self.by_code["APP9"]
        self.assertEqual(capstone.kind, "project")
        self.assertEqual(
            set(prerequisite_codes(capstone.prerequisites)), required_core
        )
        self.assertTrue(required_core.isdisjoint(electives))
        source = read(APP / "APP9.md")
        self.assertEqual(
            set(prerequisite_codes(metadata(source, "Prerequisites"))),
            required_core,
        )
        self.assertIn("Before starting Module 1", source)
        self.assertIn("assessed completion", source)
        self.assertEqual(len(assessments(source, "APP9")), 8)
        self.assertIn("unfamiliar", source.lower())
        self.assertIn("independent", source.lower())
        self.assertIn("Electives provide optional specialization", self.catalog)
        graduate_outcomes = self.catalog.split(
            "\n## Learning outcomes\n", 1
        )[1].split("\n## Program completion standard\n", 1)[0]
        self.assertNotIn("realtime features", graduate_outcomes.lower())

    def test_course_links_and_public_documentation(self):
        for entry in self.entries:
            path = APP / f"{entry.code}.md"
            source = read(path)
            with self.subTest(course=entry.code):
                for href in re.findall(r"\]\(([^)\n]+)\)", source):
                    target = unquote(href.split("#", 1)[0].strip())
                    if "://" in target or not target.endswith(".md"):
                        continue
                    self.assertTrue(
                        (path.parent / target).resolve().is_file(),
                        (path.name, href),
                    )
                self.assertNotRegex(
                    source.lower(),
                    r"legacy (?:seven|eight|nine|checkpoint|course|format)",
                )
        self.assertNotIn("migration target", self.catalog)

    def test_core_workload_summary_uses_course_specific_estimates(self):
        weeks_low = weeks_high = hours_low = hours_high = 0
        for entry in self.entries:
            if entry.classification != "core":
                continue
            source = read(APP / f"{entry.code}.md")
            duration = re.fullmatch(r"(\d+)–(\d+) weeks", entry.duration)
            workload = re.match(
                r"(\d+)–(\d+) focused hours/week",
                metadata(source, "Expected workload"),
            )
            self.assertIsNotNone(duration, entry.code)
            self.assertIsNotNone(workload, entry.code)
            low, high = map(int, duration.groups())
            weekly_low, weekly_high = map(int, workload.groups())
            self.assertLessEqual(low, high)
            self.assertLessEqual(weekly_low, weekly_high)
            weeks_low += low
            weeks_high += high
            hours_low += low * weekly_low
            hours_high += high * weekly_high
        self.assertIn(f"**{weeks_low}–{weeks_high} course-weeks**", self.catalog)
        self.assertIn(
            f"**{hours_low}–{hours_high} focused course-hours**", self.catalog
        )


if __name__ == "__main__":
    unittest.main()
