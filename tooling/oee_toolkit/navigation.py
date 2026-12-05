"""OT-I07: release-wide read-only navigation from verified OEE source."""

from __future__ import annotations

from pathlib import Path
import re

from .core import (
    ExportBlocked, REPOSITORY, SPECIFICATION, TOOL_VERSION, RULE_SET_VERSION,
    prerequisites,
)
from .release_manifest import catalog_course_rows
from .release_source import ReleaseSource, inspect_release
from .source import SourceError


def fail(path, line, message, category="parser_limitation"):
    raise SourceError(category, f"NAV001 {path}:{line}: {message}", path)


def location(path, line):
    return {"path": path, "line": line}


def table(text, heading, path):
    """Read a single supported table in the named top-level section."""
    lines = text.split("\n")
    starts = [i for i, line in enumerate(lines) if line.strip() == heading]
    if len(starts) != 1:
        fail(path, 1, f"expected one {heading} section")
    start = starts[0]
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")), len(lines))
    groups = []
    for i in range(start + 1, end):
        line = lines[i].strip()
        if line.startswith("|"):
            if i == start + 1 or not lines[i - 1].strip().startswith("|"):
                groups.append([])
            groups[-1].append((i + 1, line))
    if len(groups) != 1 or len(groups[0]) < 3:
        fail(path, start + 1, "expected one nonempty catalog table")
    def cells(line, number):
        if not line.endswith("|"):
            fail(path, number, "unsupported catalog row")
        return [part.strip() for part in line[1:-1].split("|")]
    rows = groups[0]
    columns = cells(rows[0][1], rows[0][0])
    separator = cells(rows[1][1], rows[1][0])
    if (len(set(columns)) != len(columns) or len(separator) != len(columns)
            or any(not re.fullmatch(r":?-{3,}:?", item) for item in separator)):
        fail(path, rows[0][0], "unsupported catalog header")
    result = []
    for number, line in rows[2:]:
        fields = cells(line, number)
        # The root summary row has no catalog link. All program and course
        # rows still require a value in every column.
        summary = (heading == "## Choose a program" and fields[0] == "**Total**"
                   and columns[-1] == "Catalog" and fields[-1] == "")
        required = fields[:-1] if summary else fields
        if len(fields) != len(columns) or not all(required):
            fail(path, number, "unsupported catalog cell count or empty cell")
        result.append((number, dict(zip(columns, fields)), line))
    return columns, result


def membership(row, all_core, path, line):
    if "Track" in row:
        label = row["Track"]
        if label in ("Required course", "Required project"):
            return "core"
        if label == "Elective":
            return "elective"
    elif "Status" in row:
        label = row["Status"].strip("*")
        if re.fullmatch(r"Core · (draft|tested|verified)", label):
            return "core"
        if re.fullmatch(r"Elective · (draft|tested|verified)", label):
            return "elective"
    elif all_core:
        return "core"
    fail(path, line, "unsupported or missing course membership")


def lesson_view(lesson):
    loc = lesson["location"]
    raw = lesson["raw"]
    # The parser supplies the complete matched lesson span; do not scan
    # the course a second time. Recognize bold or plain title delimiters.
    lines = raw.split("\n")
    first = lines[0].strip()
    continuation = []
    for line in lines[1:]:
        if not line.strip():
            continuation.append("")
        elif line.startswith(("  ", "\t")):
            continuation.append(line)
        elif continuation and not continuation[-1]:
            # A separate paragraph (e.g. optional practice or a milestone)
            # belongs to the module, not the preceding ordered-list item.
            break
        else:
            fail(loc["path"], loc["line"], "ambiguous lesson continuation")
    while continuation and not continuation[-1]:
        continuation.pop()
    if first.startswith("**"):
        match = re.fullmatch(r"\*\*(.+?)\*\*(?:\s+[—–-]\s+(.+))?", first)
        if not match:
            fail(loc["path"], loc["line"], "unsupported lesson title syntax")
        title, objective = match.groups()
    else:
        parts = re.split(r"\s+[—–]\s+", first, maxsplit=1)
        title, objective = parts[0], parts[1] if len(parts) == 2 else None
    if not title.strip() or (continuation and not objective):
        fail(loc["path"], loc["line"], "ambiguous lesson objective")
    result = {"ordinal": lesson["ordinal"], "title": title,
              "location": loc}
    if objective:
        result["objective"] = "\n".join([objective, *continuation])
    return result


def export_navigation(source: ReleaseSource) -> dict:
    root = "curriculum/README.md"
    inventory = set(source.list_courses())
    if not inventory:
        fail(root, 1, "no courses in verified release", "missing_input")
    columns, rows = table(source.read_file(root), "## Choose a program", root)
    if columns != ["Code", "Program", "Course files in this revision", "Catalog"]:
        fail(root, 1, "unsupported root catalog columns")
    programs = []
    seen_programs = set()
    seen_courses = set()
    all_courses = {}
    catalog_edges = {}
    for line, row, _ in rows:
        if row["Code"] == "**Total**":
            if line != rows[-1][0]:
                fail(root, line, "total must follow program rows")
            total = re.fullmatch(r"\*\*(\d+) core, (\d+) electives\*\*",
                                 row["Course files in this revision"])
            # The published root places its totals in the third cell;
            # reject a contradictory aggregate without relying on it for order.
            if not total or (int(total.group(1)), int(total.group(2))) != (
                    sum(c["membership"] == "core" for p in programs for c in p["courses"]),
                    sum(c["membership"] == "elective" for p in programs for c in p["courses"])):
                fail(root, line, "root catalog membership totals disagree", "invalid_reference")
            continue
        code_match = re.fullmatch(r"\x60([A-Z]{2,6})\x60", row["Code"])
        if not code_match:
            fail(root, line, "unsupported program code")
        program = code_match.group(1)
        if program in seen_programs or not re.fullmatch(
                r"\[[^\]]+\]\(" + program + r"/README\.md\)", row["Catalog"]):
            fail(root, line, "duplicate program or incorrect catalog link", "invalid_reference")
        seen_programs.add(program)
        count = re.fullmatch(r"(\d+) core(?:, (\d+) electives?)?",
                             row["Course files in this revision"])
        if not count:
            fail(root, line, "unsupported membership counts")
        core, elective = int(count.group(1)), int(count.group(2) or 0)
        path = f"curriculum/{program}/README.md"
        catalog = source.read_file(path)
        headers, course_rows = table(catalog, "## Courses", path)
        prereq_columns = set(headers) & {"Prerequisite", "Prerequisites", "Direct prerequisites"}
        if len(prereq_columns) != 1 or not {"Course", "Title", "Duration"} <= set(headers):
            fail(path, 1, "unsupported course catalog columns")
        supported = {"Course", "Title", "Duration", "Kind", "Type", "Status", "Track",
                     *prereq_columns}
        if set(headers) - supported:
            fail(path, 1, "unknown course catalog columns")
        prereq_column = prereq_columns.pop()
        courses = []
        for number, entry, raw in course_rows:
            matches = catalog_course_rows(raw)
            if len(matches) != 1:
                fail(path, number, "missing canonical course link")
            code, destination = matches[0].groups()
            course_path = f"curriculum/{program}/{code}.md"
            if (destination != f"{code}.md" or course_path not in inventory
                    or code in seen_courses):
                fail(path, number, "duplicate, foreign, missing or unsafe course link",
                     "invalid_reference")
            seen_courses.add(code)
            report, data = inspect_release(source, code)
            if data is None:
                raise ExportBlocked(report)
            if data["program"] != program:
                fail(path, number, "course program mismatch", "invalid_reference")
            kind = entry.get("Kind", entry.get("Type"))
            if kind and kind.strip("\x60") != data["type"]:
                fail(path, number, "catalog course type mismatch", "invalid_reference")
            if "Track" in entry and entry["Track"].startswith("Required "):
                if entry["Track"].split()[-1] != data["type"]:
                    fail(path, number, "catalog track/type mismatch", "invalid_reference")
            if "Status" in entry and entry["Status"].strip("*").split(" · ")[-1] != data["status"]:
                fail(path, number, "catalog status mismatch", "invalid_reference")
            try:
                related = prerequisites(entry[prereq_column])
            except SourceError as exc:
                fail(path, number, str(exc), exc.category)
            if not set(related) <= set(data["prerequisites"]):
                fail(path, number, "catalog/course prerequisites disagree", "invalid_reference")
            catalog_edges[code] = set(related)
            nav = data["navigation"]
            modules = [{**module, "lessons": [lesson_view(lesson)
                       for lesson in module["lessons"]]} for module in nav["modules"]]
            course = {
                "code": code, "title": entry["Title"], "type": data["type"],
                "membership": membership(entry, elective == 0, path, number),
                "status": data["status"], "catalogLocation": location(path, number),
                "location": location(course_path, 1),
                "courseSha256": source.course_sha256(course_path),
                "prerequisites": data["prerequisites"],
                "prerequisiteText": data["prerequisitesText"],
                "catalogPrerequisiteText": entry[prereq_column],
                "modules": modules,
            }
            for field in ("duration", "workload"):
                if nav[field]:
                    course[field] = nav[field]
            courses.append(course)
            all_courses[code] = (program, len(courses), course)
        if (sum(c["membership"] == "core" for c in courses) != core
                or sum(c["membership"] == "elective" for c in courses) != elective):
            fail(path, 1, "catalog membership totals disagree", "invalid_reference")
        programs.append({"code": program, "title": row["Program"],
                         "location": location(root, line), "courses": courses})
    if {c["location"]["path"] for p in programs for c in p["courses"]} != inventory:
        fail(root, 1, "catalog does not cover complete release", "invalid_reference")
    # Kahn's algorithm establishes acyclic closure without recursion.
    pending = {}
    for code, (program, order, course) in all_courses.items():
        deps = set(course["prerequisites"])
        loc = course["catalogLocation"]
        for dep in deps:
            if dep not in all_courses or dep == code:
                fail(loc["path"], loc["line"], "unresolved or self prerequisite", "invalid_reference")
            other_program, other_order, _ = all_courses[dep]
            if other_program == program and other_order >= order:
                fail(loc["path"], loc["line"], "prerequisite appears later in catalog", "invalid_reference")
        pending[code] = deps
    while pending:
        ready = {code for code, deps in pending.items() if not deps}
        if not ready:
            fail(root, 1, "cyclic prerequisite graph", "invalid_reference")
        pending = {code: deps - ready for code, deps in pending.items() if code not in ready}
    # Explicit inherited prerequisites in course metadata may be broader
    # than the direct catalog edges (e.g. SYS2 and SYS3). Require both an
    # authored inclusion qualifier and reachability in the catalog graph.
    for code, (_, _, course) in all_courses.items():
        extra = set(course["prerequisites"]) - catalog_edges[code]
        if not extra:
            continue
        reachable = set()
        frontier = list(catalog_edges[code])
        while frontier:
            dep = frontier.pop()
            if dep not in reachable:
                reachable.add(dep)
                frontier.extend(catalog_edges[dep])
        if (not extra <= reachable or not re.search(
                r"\b(?:including|includes|inherited)\b", course["prerequisiteText"], re.I)):
            loc = course["catalogLocation"]
            fail(loc["path"], loc["line"], "ambiguous catalog/course prerequisite scope",
                 "invalid_reference")
    return {
        "navigationVersion": 1,
        "source": {"repository": REPOSITORY, "releaseId": source.release_id,
                   "manifestSha256": source.manifest_sha256, "specification": SPECIFICATION,
                   "originCommit": source.revision},
        "toolkit": {"toolVersion": TOOL_VERSION, "ruleSetVersion": RULE_SET_VERSION},
        "programs": programs,
        "validation": {"structural": "passed", "manualReviewRequired": True},
    }


def protect_output(target: str, source: ReleaseSource, store: Path, lock: Path):
    if target == "-":
        return
    output = Path(target).expanduser().resolve()
    if output == lock.expanduser().resolve() or output.is_relative_to(
            (store.expanduser() / source.manifest_sha256).resolve()):
        raise SourceError("unsafe_reference", "navigation output overlaps verified input")
