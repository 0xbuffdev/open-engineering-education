# RFC 0025 — Static and dynamic linking competence in SYS1

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-03
- **Last updated:** 2026-12-03
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Strengthen SYS1's existing compiled-artifact investigation with actual
archive and shared-library linking, dependency inspection and verified
symbol-resolution diagnosis. Preserve its ISA, ABI, representation,
translation and measurement requirements. Use the same bounded C
program and assessment; no additional course, prerequisite or project.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/aff6f3c8fac3b9fa940178c923168dc7dbbc18f2),
[SEF6](../curriculum/SEF/SEF6.md) O3/O8 and AS8 already establish
separate translation, explicit linking and diagnostic literacy.
Module 2 teaches external names, build reproduction and failures at
the correct phase. Preserve that preparation.

[SYS1](../curriculum/SYS/SYS1.md) Module 2 lesson 1 introduces
objects, symbols, relocation and linking. AS1 requires a locally
compiled binary, disassembly/symbol excerpts and ABI reasoning.
Neither the outcome nor the mandatory evidence explicitly requires
contrasting archive and shared-library resolution, inspecting
runtime dependencies or diagnosing and verifying a symbol-resolution
repair. A successful single executable and a copied symbol listing
can satisfy the existing linking-related clauses without this depth.

[SYS2](../curriculum/SYS/SYS2.md) O9/AS2 addresses C/Rust FFI and ABI
safety; it is not a substitute for actual linker investigation.
SYS10 owns kernel internals. The gap is in the SYS1 assessment
contract, not the absence of linking terminology.

[Carnegie Mellon 15-213 linking instruction](https://www.cs.cmu.edu/afs/cs/academic/class/15213-m12/www/lectures/15-linking.html)
provides an academic comparison point. The
[GCC link options](https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html),
[GNU linker options](https://www.sourceware.org/binutils/docs/ld/Options.html)
and [Linux dynamic loader](https://man7.org/linux/man-pages/man8/ld.so.8.html)
describe the concrete toolchain and runtime behavior. Distinguish
target-specific ELF mechanics from C language guarantees.

## 3. Proposed change

### SYS1 outcome and teaching

Retain O1–O11 without changing their meaning. Add:

- **SYS1-O12:** Compare static archive and shared-library linking on a
  declared target; trace symbol definitions, references, relocation
  and runtime dependencies using actual artifacts, and independently
  diagnose and verify repair of a controlled symbol-resolution failure,
  distinguishing link-time from loader failures.

Map O12 in Module 2 and AS5, the material successor to AS1.
Extend the overview to disclose this investigation, its SEF6
preparation and the free local compiler, linker, archive and
inspection utilities required. Keep the original real ISA/ABI
target, defined-behavior and nonprivileged environment constraints.

Refine existing Module 2 lesson 1 to emphasize separate translation,
defined/undefined symbols and relocation entries in an actual object,
then connect the object to its final linked machine code. Retain
the distinction between C, compiler, ABI, ISA and object format.

Add two focused lessons immediately after that lesson:

- **Archive and shared-library resolution** — Build a tiny reusable
  C function and its caller as separate objects. Create an archive
  and a position-independent shared library where the selected
  target requires it. Predict which archive member or shared symbol
  supplies the reference, inspect definitions, references and a
  relevant relocation, and compare final executable dependency
  metadata. Explain why linking the teaching library statically
  does not imply a wholly static executable; distinguish build-time
  search from runtime dependency resolution.
- **Link-time and loader diagnosis** — In a disposable local fixture,
  predict and reproduce an unresolved-symbol link failure by omitting
  a provider or introducing a controlled name mismatch. Inspect
  the actual diagnostic and symbol evidence, correct its cause and
  verify the rebuilt result against an independently derived oracle.
  Separately make the teaching shared library unavailable at runtime,
  distinguish the loader error from the earlier link error, restore
  the dependency and verify recovery. Explain relevant target-specific
  search and loading behavior without changing system-wide configuration.

Renumber subsequent lessons; retain their existing content. The
two additions distinguish comparative artifact construction from
diagnosis and feedback, not a target lesson quota. Extend optional
formative feedback with an unfamiliar symbol/provider case.

### Assessment contract

AS5 succeeds AS1 (ISA, ABI, Linking, Representation and Translation
Trace). Retain all original AS1 outcomes and Work, Criteria and
Evidence clauses. Add O12.

**Work addition:** Reuse the same defined C program and introduce a
small separately translated library function with a real call
that survives the inspected build. Declare the compiler, linker,
object format, target ABI and tool versions. Independently predict
the expected output and relevant symbol/provider relationships
before inspection. Build a relocatable caller and provider, an
archive, a shared library and two runnable executables using
the same library interface, one linked to the archive and one
to the shared library. Use explicit archive selection or equivalent
documented options; no fully static system-library installation
is required. Inspect actual object/archive/shared-library symbols,
a relevant relocation and final executable dependency metadata.
Relate the observed reference to its provider, distinguishing
build-time resolution and runtime loading. Compare observed
program results against the independent oracle for both variants.

Reproduce a controlled unresolved-symbol link failure on the same
fixture. Predict the failure phase, inspect the actual diagnostic
and object/provider symbol evidence, identify the missing or
mismatched definition or selection, repair the actual cause,
rebuild and check the expected output. Separately remove the
teaching shared library from its controlled runtime search location
without altering system libraries or global loader configuration.
Observe and explain the loading failure, restore it and verify
recovery; compare with the archive-linked variant. Use only owned,
small, local artifacts and unprivileged operations. A supplied
worked example or alternate-target trace may support preparation
but cannot replace the local build, inspection, diagnosis and
verified result.

**Criteria addition:** The learner correctly distinguishes a
definition, unresolved reference, relevant relocation, selected
archive member and dynamic dependency on the declared target;
actual inspectable evidence supports the distinction. Both
variants are built and run successfully against an independently
derived output expectation. The diagnosis distinguishes a failed
link from a successfully linked executable failing during loading,
with actual before/after results and an explained corrective
intervention. A symbol table alone does not demonstrate correct
execution; an archive-linked teaching library does not establish
that all dependencies are static. The learner identifies the
limits of the selected toolchain and target and can explain how
a changed provider or dependency condition alters the result.
Preserve every original ISA, ABI, translation and optimization
criterion.

**Evidence addition:** Extend the original submission with the
library/caller sources, independent symbol and output predictions,
versioned build commands, artifact and symbol/relocation excerpts,
archive member and runtime dependency comparison, actual failure
diagnostics, repaired build/run results and concise explanation
of the selected intervention and target limits. No additional
summative submission.

Keep AS2–AS3 unchanged. Update AS4's references to the current
predecessors AS2, AS3 and AS5 without changing its unfamiliar-case
contract. Update the SYS catalog's SYS1 evidence-owner row and
outcome count; preserve all other program ownership, prerequisites
and completion conditions. Record the historical AS1 to AS5
successor relationship.

### Bounded reference investigation

A Linux/ELF example can use a C function returning twice its input
and a caller passing seven, with the expected result fourteen
derived before running. Compile the caller and provider separately;
create a local archive with `ar` and shared library with the
compiler driver. Explicitly link the archive into one executable
and use a local shared-library search location for the other.
Inspect symbol definitions/references with `nm`, relevant
relocations and dynamic dependency entries with `readelf`,
or equivalent documented tools. Omit the provider from a link
command for a negative case; temporarily rename only the
self-created shared library for the loader case. Recover both
and check the expected result. Use unique fixture names to
avoid accidentally resolving an unrelated installed library.
A Linux example is not a universal ABI or object-format rule.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain the current binary inspection | No additional effort | Does not establish comparative linking and dependency diagnosis | Reject |
| Extend SEF6 instead | Builds on C foundations | Repeats specialist depth in a common prerequisite | Reject |
| Require full linker or compiler construction | Deep implementation experience | Disproportionate to SYS1 and distinct specialist scope | Reject |
| Extend the existing SYS1 artifact assessment | Actual evidence with existing C and ABI preparation | Adds bounded build and diagnosis effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

SYS1 retains seven modules, four required assessments, its
12–16-week duration, completed-SEF entry and draft status.
Two focused lessons raise 35 to 37 lessons; O12 raises eleven
to twelve outcomes. AS5 materially succeeds AS1. SYS retains
ten courses and 51 assessments; total outcomes rise from 131
to 132. SEF6, SYS2, SYS10 and specialist curriculum contracts
remain unchanged. No new graduation gate or course.

Provisional added effort: 1–2 hours for guided archive/shared
build and artifact reasoning, 1–2 hours for independent failure
and repair, and 15–30 minutes for feedback. These estimates
are not learner measurements. Reuse the existing C artifact,
build commands and result oracle; calibrate the workload
without weakening existing criteria.

### Implementations

The current course format and free local tools suffice.
Update applicable SYS consistency tests that assume consecutive
assessment identifiers so they recognize explicit successors,
rather than renumber historical assessment identities. Maintain
complete teaching/outcome/evidence coverage and verify unchanged
assessment blocks and program metadata. No Toolkit interface
or release contract change is proposed.

### Evidence and status labels

The new evidence is material and revision-specific. Previously
accepted AS1 evidence may be reused where applicable; it does
not automatically establish O12. No status promotion or
independent academic acceptance is implied.

### Conformance

The current course format and conformance definitions remain
unchanged. Current-source consumers must retain the revised
assessment identity and evidence clauses. Prior released
curriculum and recorded assessments remain revision-bound.

### Licensing and governance

No licensing, attribution or governance-policy change.
The material course-contract amendment requires public RFC
acceptance before separate implementation.

## 6. Compatibility and transition

AS5 materially succeeds AS1. Preserve the historical decision
and its source revision; do not rewrite previous evidence.
Current completion requires AS2–AS5, including all original AS1
criteria under AS5 and the O12 evidence. An equivalent-evidence
review must independently establish the new requirements.
Update current references and catalog counts, preserving existing
assessment identities and immutable releases. No automatic
publication, consumer repin or status promotion.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Confusing archive linking with fully static executables | High | Inspect actual dependency metadata and qualify the claim |
| Tool or platform assumptions | Material | Declare Linux target and free tools; document equivalents and resource access |
| Copied diagnostics without reasoning | High | Predict, inspect, repair and independently verify an actual controlled case |
| Excess learner workload | Material | Reuse one existing small C program and avoid new submissions |
| Unsafe loader configuration | Material | Restrict changes to disposable owned artifacts and local paths |

## 8. Validation plan

After acceptance, compare original SYS1 outcomes and AS1 clauses
against the reviewed revision; preserve all original requirements.
Check O12 module/assessment mappings, AS5 successor documentation,
AS2/AS3 retention, AS4 reference-only updates, lesson numbering,
catalog counts and unchanged prerequisites. Add focused regression
coverage for actual archive/shared builds, independent oracle,
symbol and relocation evidence, link/loader distinction and
verified recovery. Run applicable SYS integrity, current curriculum,
inventory, Markdown, links, public boundary, source-pinned export
and installed-consumer checks. Verify any changed consistency
tests preserve coverage for other SYS courses.

Exercise a tiny local reference fixture to check actual symbol,
relocation, dependency, link-error and loader-error observations.
Separate this technical check from independent reviewer calibration,
unfamiliar learner diagnosis, accessible tool availability and
measured workload. No supplied example is sufficient evidence
of learner mastery.

## 9. Open questions

Independent learner workload, accessible tool availability and
reviewer agreement remain unresolved. Broader binary formats,
linker implementation, compiler construction and specialist
curriculum expansion remain outside this decision.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/344#issuecomment-7365966050))
- **Decision date:** 2026-12-03
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish actual comparative linking and independently verified link/loader diagnosis within the existing SYS1 artifact assessment, preserving SEF6 and SYS2 responsibilities.
- **Conditions:** Retain existing outcomes, criteria, prerequisite boundaries and free local access; independent academic and learner/reviewer validation remain separate. No release, repin or status promotion.
- **Implementation pull request:** [#345](https://github.com/0xbuffdev/open-engineering-education/pull/345), merged at `d28300b160c93483fdfcdf4471c701d7ba0fbefe`. Applicable hosted and independent learner validation remain separate.
