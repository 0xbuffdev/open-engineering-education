"""Current SYS prerequisite, evidence and graduation contract regressions."""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SYS = ROOT / "curriculum" / "SYS"
CATALOG = SYS / "README.md"
ORDER = ("SYS1", "SYS2", "SYS10", "SYS3", "SYS4",
         "SYS5", "SYS6", "SYS7", "SYS8", "SYS9")
PREREQUISITES = {
    "SYS1": (),
    "SYS2": ("SYS1",),
    "SYS10": ("SYS1", "SYS2"),
    "SYS3": ("SYS10",),
    "SYS4": ("SYS2", "SYS3"),
    "SYS5": ("SYS2", "SYS3"),
    "SYS6": ("SYS4", "SYS5"),
    "SYS7": ("SYS3", "SYS4"),
    "SYS8": ("SYS6", "SYS7"),
    "SYS9": tuple(x for x in ORDER if x != "SYS9"),
}


def read(path):
    return path.read_text(encoding="utf-8")


def metadata(source, name):
    match = re.search(rf"(?m)^\*\*{re.escape(name)}:\*\* (.+)$", source)
    assert match, name
    return match.group(1)


def assessment_blocks(source, code):
    section = source.split("\n## Completion requirements\n", 1)[1]
    markers = list(re.finditer(
        rf"(?m)^- \*\*({re.escape(code)}-AS\d+)\*\* — ", section
    ))
    return [
        (match.group(1), section[match.start():
         markers[i + 1].start() if i + 1 < len(markers) else len(section)])
        for i, match in enumerate(markers)
    ]


class SYSProgramConsistencyTests(unittest.TestCase):
    def test_catalog_order_and_source_metadata(self):
        catalog = read(CATALOG)
        rows = re.findall(
            r"(?m)^\| \[(SYS\d+)\]\(\1\.md\) \| ([^|]+) \| "
            r"([^|]+) \| ([^|]+) \| (.+?) \| Core · draft \|$",
            catalog,
        )
        self.assertEqual(tuple(x[0] for x in rows), ORDER)
        encountered = set()
        for code, title, duration, _prereq, kind in rows:
            with self.subTest(course=code):
                source = read(SYS / f"{code}.md")
                self.assertEqual(source.splitlines()[0], f"# {code} — {title.strip()}")
                self.assertEqual(metadata(source, "Duration"), duration.strip())
                self.assertEqual(metadata(source, "Status"),
                                 chr(96) + "draft" + chr(96))
                self.assertEqual(metadata(source, "Specification"),
                                 chr(96) + "v0.2.0" + chr(96))
                self.assertEqual(metadata(source, "Type"), kind.strip())
                if code == "SYS1":
                    self.assertIn("[SEF10](../SEF/SEF10.md)",
                                  metadata(source, "Prerequisites"))
                else:
                    refs = re.findall(
                        r"\[(SYS\d+)\]\(SYS\d+\.md\)",
                        metadata(source, "Prerequisites")
                    )
                    if code == "SYS9":
                        self.assertIn("assessed completion",
                                      metadata(source, "Prerequisites"))
                        self.assertEqual(set(refs),
                                         {"SYS1", "SYS8", "SYS10"})
                    else:
                        self.assertEqual(set(refs), set(PREREQUISITES[code]))
                self.assertTrue(set(PREREQUISITES[code]).issubset(encountered))
                encountered.add(code)
        self.assertEqual(encountered, set(ORDER))

    def test_every_outcome_has_teaching_and_summative_evidence(self):
        total_outcomes = 0
        total_assessments = 0
        for code in ORDER:
            with self.subTest(course=code):
                source = read(SYS / f"{code}.md")
                outcomes = re.findall(
                    rf"(?m)^- \*\*({re.escape(code)}-O\d+):\*\*", source
                )
                self.assertTrue(outcomes)
                self.assertEqual(outcomes,
                                 [f"{code}-O{i}" for i in
                                  range(1, len(outcomes) + 1)])
                known = set(outcomes)
                modules = source.split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1
                )[0]
                starts = list(re.finditer(r"(?m)^### Module (\d+) — ", modules))
                self.assertTrue(starts)
                self.assertEqual(
                    [int(m.group(1)) for m in starts],
                    list(range(1, len(starts) + 1)),
                )
                taught = set()
                for i, start in enumerate(starts):
                    end = starts[i + 1].start() if i + 1 < len(starts) else len(modules)
                    block = modules[start.start():end]
                    self.assertEqual(block.count("#### Outcomes"), 1)
                    self.assertEqual(block.count("#### Lessons"), 1)
                    targets, lessons = block.split("#### Lessons", 1)
                    refs = re.findall(rf"(?m)^- ({code}-O\d+)$", targets)
                    self.assertTrue(refs)
                    self.assertEqual(len(refs), len(set(refs)))
                    self.assertTrue(set(refs).issubset(known))
                    taught.update(refs)
                    numbered = [int(v) for v in re.findall(r"(?m)^(\d+)\. ", lessons)]
                    self.assertTrue(numbered)
                    self.assertEqual(numbered, list(range(1, len(numbered) + 1)))
                    self.assertEqual(
                        len(re.findall(r"(?m)^\d+\. \*\*.+?\*\* — \S", lessons)),
                        len(numbered),
                    )
                self.assertEqual(taught, known)
                assessments = assessment_blocks(source, code)
                self.assertTrue(assessments)
                self.assertEqual(
                    [x[0] for x in assessments],
                    (["SYS1-AS5", "SYS1-AS2", "SYS1-AS3", "SYS1-AS4"]
                     if code == "SYS1" else
                     ["SYS4-AS6", "SYS4-AS2", "SYS4-AS3", "SYS4-AS4", "SYS4-AS5"]
                     if code == "SYS4" else
                     ["SYS8-AS6", "SYS8-AS2", "SYS8-AS3", "SYS8-AS4", "SYS8-AS5"]
                     if code == "SYS8" else
                     [f"{code}-AS{i}" for i in range(1, len(assessments) + 1)]),
                )
                covered = set()
                for id_, block in assessments:
                    self.assertTrue(id_.startswith(code + "-AS"))
                    for field in ("Outcomes", "Work", "Criteria", "Evidence"):
                        self.assertRegex(
                            block, rf"(?m)^  - \*\*{field}:\*\* \S"
                        )
                    match = re.search(r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block)
                    self.assertIsNotNone(match)
                    refs = set(re.findall(rf"{code}-O\d+", match.group(1)))
                    self.assertTrue(refs)
                    self.assertTrue(refs.issubset(known))
                    covered.update(refs)
                self.assertEqual(covered, known)
                self.assertNotIn("UNIX-SYS-BOUNDARY.md", source)
                self.assertNotIn("### Historical evidence", source)
                self.assertNotIn("The consolidation removes", source)
                self.assertNotRegex(source, r"\n{3,}")
                total_outcomes += len(outcomes)
                total_assessments += len(assessments)
        catalog = read(CATALOG)
        self.assertIn(
            f"**{total_outcomes} learning outcomes and "
            f"{total_assessments} required summative assessments**", catalog
        )

    def test_sys1_linking_competency_and_assessment_successor(self):
        source = read(SYS / "SYS1.md")
        blocks = dict(assessment_blocks(source, "SYS1"))
        self.assertEqual(list(blocks), [
            "SYS1-AS5", "SYS1-AS2", "SYS1-AS3", "SYS1-AS4",
        ])
        self.assertEqual(source.count("SYS1-AS1"), 1)
        self.assertIn("replaces historical SYS1-AS1 with SYS1-AS5", source)
        self.assertIn("Current completion requires AS2–AS5", source)
        self.assertIn("SYS1-AS2, SYS1-AS3 and SYS1-AS5", blocks["SYS1-AS4"])
        self.assertIn("**all twelve course outcomes**", source)
        self.assertEqual(metadata(source, "Duration"), "12–16 weeks")
        self.assertEqual(metadata(source, "Prerequisites"),
                         "[SEF10](../SEF/SEF10.md) (completed SEF)")
        module_text = source.split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", module_text)), 7)
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 38)
        module = module_text.split("### Module 2 — ", 1)[1].split(
            "### Module 3 — ", 1
        )[0]
        self.assertIn("- SYS1-O12", module.split("#### Lessons")[0])
        self.assertIn("2. **Archive and shared-library resolution**", module)
        self.assertIn("3. **Link-time symbol failure and repair**", module)
        self.assertIn("4. **Runtime loader failure and recovery**", module)
        block = blocks["SYS1-AS5"]
        self.assertEqual(
            re.findall(r"SYS1-O\d+", re.search(
                r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
            ).group(1)),
            ["SYS1-O1", "SYS1-O2", "SYS1-O3", "SYS1-O6", "SYS1-O8", "SYS1-O12"],
        )
        required = {
            "Work": (
                "nested calls, a struct and an indexed memory access",
                "compare two optimization settings",
                "register/stack changes, preserved state, layout/endianness",
                "missing mapping, denied access and mapping-change/invalidation",
                "compiler, linker, object format, target ABI and tool versions",
                "expected output and relevant symbol/provider relationships before inspection",
                "a relocatable caller and provider, an archive, a shared library",
                "one linked to the archive and one to the shared library",
                "explicit archive selection",
                "no fully static system-library installation is required",
                "actual object/archive/shared-library symbols",
                "a relevant relocation and final executable dependency metadata",
                "independent oracle for both variants",
                "controlled unresolved-symbol link failure",
                "actual diagnostic and object/provider symbol evidence",
                "repair the actual cause, rebuild and check the expected output",
                "controlled runtime search location",
                "without altering system libraries or global loader configuration",
                "restore it and verify recovery",
                "compare with the archive-linked variant",
                "cannot replace the local build, inspection, diagnosis and verified result",
            ),
            "Criteria": (
                "local binary can be rebuilt",
                "same defined observable behavior is checked across optimization settings",
                "Missing page, TLB miss, access denial and C pointer invalidity",
                "ISO C, compiler, ABI, ISA, microarchitecture or OS",
                "selected archive member and dynamic dependency",
                "Both variants are built and run successfully",
                "independently derived output expectation",
                "failed link from a successfully linked executable failing during loading",
                "actual before/after results",
                "does not establish that all dependencies are static",
                "changed provider or dependency condition",
            ),
            "Evidence": (
                "Source/inputs and independent expected outputs",
                "annotated machine-state trace",
                "hand-computed layout and translation tables",
                "at least one locally compiled binary must be inspected",
                "library/caller sources",
                "independent symbol and output predictions",
                "versioned build commands",
                "artifact and symbol/relocation excerpts",
                "archive member and runtime dependency comparison",
                "actual failure diagnostics",
                "repaired build/run results",
                "No additional summative submission",
            ),
        }
        for field, phrases in required.items():
            clause = re.search(
                rf"(?m)^  - \*\*{field}:\*\* (.+)$", block
            ).group(1)
            for phrase in phrases:
                with self.subTest(field=field, phrase=phrase):
                    self.assertIn(phrase, clause)
        catalog = read(CATALOG)
        self.assertIn("134 learning outcomes and 51 required summative assessments", catalog)
        self.assertIn("Machine/ABI and linking trace (`SYS1-AS5`)", catalog)
        self.assertNotIn("SYS1-AS1", catalog)

    def test_sys4_service_path_diagnosis_and_assessment_successor(self):
        source = read(SYS / "SYS4.md")
        blocks = dict(assessment_blocks(source, "SYS4"))
        self.assertEqual(list(blocks), [
            "SYS4-AS6", "SYS4-AS2", "SYS4-AS3", "SYS4-AS4", "SYS4-AS5",
        ])
        self.assertEqual(source.count("SYS4-AS1"), 1)
        self.assertIn("replaces historical SYS4-AS1 with SYS4-AS6", source)
        self.assertIn("Current completion requires AS2–AS6", source)
        self.assertIn("O1/O4/O8/O9/O12/O14 remain mandatory under AS2–AS4 and AS6",
                      blocks["SYS4-AS5"])
        self.assertIn("**Five summative assessments establish all fourteen SYS4 outcomes.**", source)
        self.assertEqual(metadata(source, "Duration"), "14–18 weeks")
        self.assertEqual(metadata(source, "Prerequisites"),
                         "[SYS2](SYS2.md), [SYS3](SYS3.md)")
        self.assertIn("No APP or SEC enrollment", source)
        self.assertIn("**loopback-only, unauthenticated teaching service**", source)
        module_text = source.split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", module_text)), 9)
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 61)
        module = module_text.split("### Module 1 — ", 1)[1].split(
            "### Module 2 — ", 1
        )[0]
        self.assertIn("- SYS4-O14", module.split("#### Lessons")[0])
        self.assertIn("O17/AS10 forwarding and TCP/UDP preparation", module)
        self.assertIn("5. **DNS resolution, address selection and caching**", module)
        self.assertIn("6. **Diagnose name-resolution failures**", module)
        self.assertIn("8. **Transport alternatives and local authority**", module)
        self.assertIn("9. **Authenticated transport and identity diagnosis**", module)
        self.assertIn("10. **Diagnose the complete service path**", module)
        block = blocks["SYS4-AS6"]
        self.assertEqual(
            re.findall(r"SYS4-O\d+", re.search(
                r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
            ).group(1)),
            ["SYS4-O1", "SYS4-O2", "SYS4-O5", "SYS4-O8", "SYS4-O11", "SYS4-O14"],
        )
        required = {
            "Work": (
                "versioned binary/text byte protocol",
                "five distinct socket/stream scenarios",
                "split header/body, coalesced requests, incomplete EOF",
                "half-close/reset distinction",
                "State application authority and TLS/authentication boundaries",
                "synthetic names", "declared resolver responses/cache state",
                "IPv4/IPv6 address candidates", "route/interface/namespace assumptions",
                "TLS reference identity/trust policy",
                "Before inspecting evidence, derive the expected result",
                "A/AAAA selection case", "negative name result",
                "unavailable resolver or stale-answer case",
                "an applicable route and an absent or incorrect route",
                "chosen interface and next hop",
                "real owned unprivileged loopback TCP connection",
                "successful known byte exchange",
                "connection refusal or bounded timeout",
                "validating client", "declared trust anchors",
                "successful verified connection, wrong-name rejection and untrusted-issuer rejection",
                "no certificate-validation bypass is permitted",
                "label them as supplied, not locally executed",
                "independently checkable expected results",
                "AS2–AS4 server remains loopback-only and unauthenticated",
                "at least two plausible explanations",
                "minimal justified correction or safe refusal",
                "changed supplied record or executable fixture, not invented execution",
                "no additional summative submission",
            ),
            "Criteria": (
                "exact parser offsets and expected accept/reject/response decisions",
                "TCP write, segment or acknowledgement",
                "malformed, oversized and trailing-extra-byte case",
                "actual local socket and authenticated-transport cases",
                "negative name resolution",
                "resolver failure or stale result",
                "connection refusal/timeout, wrong identity and untrusted issuer",
                "route selection does not demonstrate packet delivery",
                "TCP success does not establish TLS or application authorization",
                "supplied records and model results",
                "No claim of deployed network protection",
            ),
            "Evidence": (
                "Public protocol grammar and byte layouts",
                "five annotated TCP/connection histories",
                "parser transition table",
                "existing SEF7 preparation reference",
                "independent expected-outcome matrix",
                "resolver/cache and route/namespace inputs and decisions",
                "actual loopback connection/byte-exchange results",
                "transport reference identity, trust inputs",
                "positive/negative validation results with provenance",
                "changed-condition diagnosis and checked correction or refusal",
            ),
        }
        for field, phrases in required.items():
            clause = re.search(
                rf"(?m)^  - \*\*{field}:\*\* (.+)$", block
            ).group(1)
            for phrase in phrases:
                with self.subTest(field=field, phrase=phrase):
                    self.assertIn(phrase, clause)
        catalog = read(CATALOG)
        self.assertIn("134 learning outcomes and 51 required summative assessments", catalog)
        self.assertIn("DNS/route/socket/identity diagnosis (`SYS4-AS6`)", catalog)
        self.assertNotIn("SYS4-AS1", catalog)

    def test_sys8_delivery_model_capacity_and_assessment_successor(self):
        source = read(SYS / "SYS8.md")
        blocks = dict(assessment_blocks(source, "SYS8"))
        self.assertEqual(list(blocks), [
            "SYS8-AS6", "SYS8-AS2", "SYS8-AS3", "SYS8-AS4", "SYS8-AS5",
        ])
        self.assertEqual(source.count("SYS8-AS1"), 1)
        self.assertIn("replaces historical SYS8-AS1 with SYS8-AS6", source)
        self.assertIn("Current completion requires AS2–AS6", source)
        self.assertIn("according to AS6's contract", blocks["SYS8-AS2"])
        self.assertIn("SYS8-O2/O3/O5/O6/O9/O10/O11/O13 remain independently mandatory",
                      blocks["SYS8-AS5"])
        self.assertIn("under AS2–AS4 and AS6", blocks["SYS8-AS5"])
        self.assertIn("**Five required summative evaluations establish SYS8-O1–SYS8-O13.**",
                      source)
        self.assertEqual(metadata(source, "Duration"), "12–16 weeks")
        self.assertEqual(metadata(source, "Prerequisites"),
                         "[SYS6](SYS6.md), [SYS7](SYS7.md)")
        self.assertIn("no APP7 or APP16 credit, cloud login or provider deployment is required",
                      source)
        module_text = source.split("\n## Modules\n", 1)[1].split(
            "\n## Completion requirements\n", 1
        )[0]
        self.assertEqual(len(re.findall(r"(?m)^### Module \d+ — ", module_text)), 9)
        self.assertEqual(len(re.findall(r"(?m)^\d+\. ", module_text)), 63)
        for number, lesson_title in (
            (2, "2. **Delivery models and responsibility boundaries**"),
            (3, "5. **Fixed capacity, vertical changes and saturation**"),
            (3, "6. **Bounded horizontal scaling and ready capacity**"),
            (3, "8. **RTO, RPO and consistent recovery points**"),
            (3, "9. **Independently verified restore**"),
            (8, "2. **Compare delivery cost and decision sensitivity**"),
        ):
            module = module_text.split(f"### Module {number} — ", 1)[1].split(
                f"### Module {number + 1} — ", 1
            )[0]
            self.assertIn("- SYS8-O13", module.split("#### Lessons")[0])
            self.assertIn(lesson_title, module)
        block = blocks["SYS8-AS6"]
        self.assertEqual(
            re.findall(r"SYS8-O\d+", re.search(
                r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
            ).group(1)),
            ["SYS8-O1", "SYS8-O2", "SYS8-O3", "SYS8-O4", "SYS8-O10", "SYS8-O13"],
        )
        required = {
            "Work": (
                "at least two viable component architectures",
                "SLI numerator/denominator", "consistency/durability constraints",
                "bad and missing requests",
                "VM-hosted, container-packaged, managed-service and serverless",
                "overlapping rather than mutually exclusive",
                "at least two feasible delivery alternatives",
                "responsibility matrix", "network and identity boundaries",
                "data custody/backup/restore", "capacity/quota",
                "version/date-labeled genuine provider documentation",
                "two actual local service configurations with matched useful work",
                "independently specified expected results",
                "SYS7 repeated-trial discipline",
                "offered/admitted/completed/refused/error accounting",
                "Never treat two local processes as independent cloud hosts",
                "fixed capacity, vertical changes",
                "desired versus ready capacity, finite maximum",
                "shared resource bottleneck",
                "additional workers do not increase safe capacity",
                "Preserve the original state and quorum safety contract",
                "not actual automatic reconciliation",
                "illustrative common-period total cost",
                "persistent storage/backup, data transfer, observability and operator effort",
                "Independently calculate or cross-check",
                "recompute the capacity, cost and responsibility consequences",
                "No fabricated measurements, live vendor quotations or deployment claims",
                "revisit the delivery decision after AS2 measurements are available",
                "Iteration does not waive either assessment",
                "No separate summative submission",
            ),
            "Criteria": (
                "SLI never hides rejected or timed-out eligible requests",
                "shared-failure domains",
                "SYS6 safety guarantees and SYS7 offered-load evidence",
                "at least two feasible alternatives and explicit rejection",
                "rather than assuming managed infrastructure transfers all responsibility",
                "Actual matched local observations and independent useful-work checks",
                "hypothetical provider limits, costs, modeled scaling and untested availability",
                "startup and ready capacity, saturation, shared bottlenecks",
                "stateful and quorum safety is not weakened",
                "consistent workload and budget assumptions",
                "changed-constraint calculation",
                "No inference of hosted deployment, cloud certification, implemented autoscaling or commercial SLA",
            ),
            "Evidence": (
                "Public requirements and SLI/SLO grammar",
                "error-budget arithmetic", "two-option decision matrix",
                "four-arrangement comparison and responsibility matrix",
                "raw matched local configuration observations or exact predecessor evidence references",
                "independent correctness and capacity expectations",
                "ready-capacity and bottleneck cases",
                "cost units/rates/unknowns and independent calculation",
                "changed-constraint results and the final decision rationale",
                "Link relevant AS2 evidence",
                "local measurements, supplied facts, estimates and untested provider behavior",
            ),
        }
        for field, phrases in required.items():
            clause = re.search(
                rf"(?m)^  - \*\*{field}:\*\* (.+)$", block
            ).group(1)
            for phrase in phrases:
                with self.subTest(field=field, phrase=phrase):
                    self.assertIn(phrase, clause)
        catalog = read(CATALOG)
        self.assertIn("134 learning outcomes and 51 required summative assessments", catalog)
        self.assertIn("Architecture and delivery-model decision (`SYS8-AS6`)", catalog)
        self.assertNotIn("SYS8-AS1", catalog)

    def test_separated_storage_and_workload_instruction(self):
        for code, number, count, titles in (
            ("SYS5", 5, 68, (
                "5. **Checked sparse index lookup**",
                "6. **Optional Bloom filters and membership limits**",
            )),
            ("SYS7", 2, 61, (
                "3. **Open-loop and closed-loop arrivals**",
                "4. **Coordinated omission and delayed observations**",
            )),
        ):
            with self.subTest(course=code):
                source = read(SYS / f"{code}.md")
                modules = source.split("\n## Modules\n", 1)[1].split(
                    "\n## Completion requirements\n", 1
                )[0]
                self.assertEqual(len(re.findall(r"(?m)^\d+\. ", modules)), count)
                module = modules.split(f"### Module {number} — ", 1)[1].split(
                    f"### Module {number + 1} — ", 1
                )[0]
                for title in titles:
                    self.assertIn(title, module)
                self.assertLess(module.index(titles[0]), module.index(titles[1]))
                if code == "SYS5":
                    self.assertIn("a Bloom filter implementation remains optional", module)

    def test_capstone_admission_and_graduation_are_independent(self):
        source = read(SYS / "SYS9.md")
        self.assertEqual(metadata(source, "Type"),
                         chr(96) + "project" + chr(96))
        self.assertIn("Before capstone admission", source)
        self.assertIn("**Before starting assessed implementation**", source)
        self.assertIn("**SYS1–SYS8 and SYS10**", source)
        self.assertIn("**two independent judgments**", source)
        self.assertIn("**(1)**", source)
        self.assertIn("**(2)**", source)
        first_five = assessment_blocks(source, "SYS9")[:5]
        first_coverage = set()
        for _, block in first_five:
            declaration = re.search(
                r"(?m)^  - \*\*Outcomes:\*\* (.+)$", block
            )
            self.assertIsNotNone(declaration)
            first_coverage.update(re.findall(r"SYS9-O\d+", declaration.group(1)))
        self.assertEqual(
            first_coverage,
            {f"SYS9-O{i}" for i in range(1, 15)} -
            {"SYS9-O12", "SYS9-O14"},
        )
        as6 = assessment_blocks(source, "SYS9")[5][1]
        self.assertIn("SYS9-O12, SYS9-O14", as6)
        self.assertIn("independently derived", source)
        self.assertIn("two different relevant failure families", source)
        self.assertIn("five independent raw timed trials", source)

    def test_workload_summary_uses_course_specific_estimates(self):
        weeks_low = weeks_high = hours_low = hours_high = 0
        for code in ORDER:
            source = read(SYS / f"{code}.md")
            duration = re.fullmatch(r"(\d+)–(\d+) weeks",
                                    metadata(source, "Duration"))
            workload = re.match(r"(\d+)–(\d+) focused hours/week",
                                metadata(source, "Expected workload"))
            self.assertIsNotNone(duration, code)
            self.assertIsNotNone(workload, code)
            low, high = map(int, duration.groups())
            weekly_low, weekly_high = map(int, workload.groups())
            self.assertGreater(low, 0)
            self.assertGreater(weekly_low, 0)
            self.assertLessEqual(low, high)
            self.assertLessEqual(weekly_low, weekly_high)
            weeks_low += low
            weeks_high += high
            hours_low += low * weekly_low
            hours_high += high * weekly_high
        catalog = read(CATALOG)
        self.assertIn(f"**{weeks_low}–{weeks_high} course-weeks**", catalog)
        self.assertIn(f"**{hours_low:,}–{hours_high:,} focused hours**", catalog)

    def test_catalog_assessment_ownership_references_current_ids(self):
        catalog = read(CATALOG)
        ownership = catalog.split("## Graduate competence and assessment ownership", 1)[1].split(
            "## Program completion standard", 1
        )[0]
        rows = re.findall(
            r"(?m)^\| [^|]+ \| \[(SYS\d+)\]\(\1\.md\) \| ([^|]+) \|$",
            ownership,
        )
        self.assertEqual(tuple(code for code, _ in rows), ORDER)
        for code, evidence in rows:
            with self.subTest(course=code):
                actual = {id_ for id_, _ in assessment_blocks(
                    read(SYS / f"{code}.md"), code
                )}
                listed = set()
                pattern = rf"\x60({code}-AS(\d+))\x60(?:–\x60({code}-AS(\d+))\x60)?"
                for match in re.finditer(pattern, evidence):
                    first = int(match.group(2))
                    last = int(match.group(4)) if match.group(4) else first
                    self.assertLessEqual(first, last)
                    listed.update(f"{code}-AS{n}" for n in range(first, last + 1))
                self.assertEqual(listed, actual)

    def test_published_local_links_and_current_scope(self):
        self.assertFalse(
            (ROOT / "curriculum" / "SEF" / "UNIX-SYS-BOUNDARY.md").exists()
        )
        for path in [CATALOG] + [SYS / f"{code}.md" for code in ORDER]:
            with self.subTest(file=path.name):
                source = read(path)
                for href in re.findall(r"\]\(([^)\n]+)\)", source):
                    target = unquote(href.split("#", 1)[0].strip())
                    if not target.endswith(".md") or "://" in target:
                        continue
                    self.assertTrue((path.parent / target).resolve().is_file(),
                                    (path.name, href))
        catalog = read(CATALOG)
        self.assertIn("No SEF7 outcome or assessment is transferred", catalog)
        self.assertIn("All ten courses remain educationally", catalog)


if __name__ == "__main__":
    unittest.main()
