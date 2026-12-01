# RFC 0008 — Foundational machine execution and memory literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [SEF maintenance #273](https://github.com/0xbuffdev/open-engineering-education/issues/273) (related scope review; not approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Require bounded reasoning about native calls, memory hierarchy and access locality in SEF6, and process address spaces in SEF7. Reuse the existing C build, pointer and child-process investigations. Do not expand SEF1's reference machine, introduce a hardware simulator, add kernel implementation or require a new standalone assessment. Preserve every predecessor outcome and substantive assessment obligation.

## 2. Problem

The [reviewed public source](https://github.com/0xbuffdev/open-engineering-education/tree/2680e811b41edd4b5c192030de3feedbda0d907b) already establishes important foundations. The distinction is between those required performances and the following remaining bounded transfer questions:

| Course and source | Existing required depth | Scope decision |
| --- | --- | --- |
| [SEF1](../curriculum/SEF/SEF1.md), O3–O7, AS2/AS3 | Register, RAM, ALU and instruction/device state traces | Keep the deterministic model and explicit exclusions; do not add cache, stack or paging hardware |
| [SEF2](../curriculum/SEF/SEF2.md), O1/AS1 | CPython bytecode versus native CPU instructions | Preserve interpreter-specific evidence |
| [SEF4](../curriculum/SEF/SEF4.md), O3/AS2 | Recursion, termination, call-stack space and tree invariants | Preserve algorithmic stack reasoning; do not repeat recursive implementation |
| [SEF6](../curriculum/SEF/SEF6.md), O3/O4/O5/O8/O9, AS2/AS3/AS5 | C translation, call-by-value, pointer traces, lifetimes, optional backtrace or supplied diagnostics | Native call-state and memory-locality reasoning are not separately required; add bounded evidence without claiming C dictates an ABI or memory layout |
| [SEF7](../curriculum/SEF/SEF7.md), O3/O4/O10, AS2 | Fork, exec, wait, signals and process/resource lifecycles | Memory-copy preparation exists, but address-space identity and isolation are not required evidence |
| [SYS1](../curriculum/SYS/SYS1.md), O1/O5/O6/O7/O10 | Named ISA/ABI, cache/tag/replacement, translation/TLB models, configurable locality simulator and controlled benchmarks | Preserve quantitative architecture and implementation depth |
| [SYS10](../curriculum/SYS/SYS10.md), O5 | Kernel mapping, faults, ownership, page-table and TLB mechanisms | Preserve source-grounded kernel depth |

Existing source coverage is not proof of learner performance. These gaps concern ordinary transferable programming and operating-system literacy, not a demonstrated need for specialist processor or kernel construction in SEF. The [CS2023 architecture and organization core](https://csed.acm.org/ar-cs-core/) and [operating systems core](https://csed.acm.org/os-cs-core/) offer disciplinary context; they do not impose a course-count or implementation-depth requirement.

## 3. Proposed change

### SEF6 — Native calls and memory access

Add independently stated outcomes:

- `SEF6-O17`: Interpret a bounded native call/return trace under a declared target or teaching calling convention, relating arguments, local state and caller-visible results to source behavior without conflating C semantics with target-specific machine layout.
- `SEF6-O18`: Explain the roles of registers, caches, main memory and persistent storage, and predict the spatial and temporal locality of small declared memory-access traces without inferring actual cache events or elapsed time solely from source order.

Prepare O17 in existing Module 2 after function contracts and scope. A focused lesson should connect source calls and returned values to a supplied machine trace with nested calls, live local values and return destinations. Explain that arguments and local variables may reside in registers, memory or be optimized away; a supplied teaching convention is not a universal native ABI. Do not require assembly programming or another tool.

Prepare O18 in existing Module 3 after valid array positions and pointer differences. Distinguish a register from a cache, RAM and persistent storage; reason about repeated use and adjacent elements versus a spaced access pattern in a declared simplified model. Explain why equal operation counts can produce different memory behavior and why source order, compiler optimization, cache policy and prefetching limit actual timing predictions. Separate hierarchy from access-pattern preparation only if the instructional objectives need distinct lesson boundaries. No simulator implementation, hardware performance counters, actual benchmark or timing threshold is required.

Replace existing AS2 with successor `SEF6-AS8` in the same position. Preserve all existing mapped outcomes, build/source/pointer obligations, criteria and evidence, adding O17/O18 and the following short investigation within the same submission:

- Work: Interpret one small supplied nested-call trace with a declared argument, local-state and return convention. Predict caller-visible results and identify an inconsistent return destination or state change. Compare two legal equal-length access sequences over a declared array layout and line size, tracking which byte ranges are reused or first encountered, with an unfamiliar changed stride or repeated-access case. Relate those patterns to the roles of registers, caches, RAM and persistent storage.
- Criteria: The trace respects its specified convention and source-level behavior; caller-owned objects, automatic lifetime and target storage placement are distinguished. The access explanation identifies spatial and temporal locality using independently checked addresses and line groupings; invalid out-of-bounds cases are rejected without execution. No actual cache hit/miss count, hardware timing, persistence or universal stack layout is claimed from the simplified examples. No new independent project is required.
- Evidence: Annotated call/return state and source relationship, two access-pattern tables with declared assumptions and independently expected results, the corrected unfamiliar case, and a concise hierarchy and limitation explanation integrated with the existing AS2 evidence.

### SEF7 — Process address spaces and protection

Add `SEF7-O15`:

> Explain and demonstrate the distinction between a process-relative virtual address, the backing memory or mapping, and process protection; predict parent/child private-state behavior across fork and successful exec without assuming numerical pointer equality implies shared physical storage.

Prepare O15 in existing Module 2 after child process and inherited resources. Clarify separate address-space identity, virtual-to-physical translation at a conceptual level, permissions, unmapped access and private mappings. Contrast copied process state, potentially shared resources and copy-on-write as a possible implementation technique; do not promise that fork eagerly copies physical memory. Distinguish successful exec replacing the process image from creating a new PID. Keep existing descriptor and signal preparation intact.

Replace AS2 with successor `SEF7-AS8` in its existing position, retaining every original requirement and adding O15:

- Work: Extend the controlled single-threaded child fixture with an initialized ordinary private variable; before fork predict parent and child values, have the child modify its own value, report it through an owned pipe or other bounded observable channel and reap the child. Verify that the parent's value remains as predicted. Explain a supplied simple pair of process-relative mappings using the same virtual address and different backing frames or permissions; distinguish mapped private state, explicitly shared mapping and invalid/unmapped access. Explain the change in process image after successful exec; do not perform an invalid memory access to prove protection.
- Criteria: Independently predicted private-state values match the observed parent/child fixture. Memory-copy semantics are not confused with shared descriptors or eager physical copying. Identical pointer representations in different processes do not establish physical identity; the supplied mapping and permission examples are interpreted under their declared assumptions. The explanation distinguishes process identity from its program image and identifies what the fixture does not establish about physical frames, page faults or kernel internals. All pre-existing launcher, error-pipe, signal, cleanup and wait criteria remain binding.
- Evidence: Minimal extension of the existing launcher/child investigation, predicted and observed values, documented bounded cleanup and commands, mapping/protection diagram or accessible equivalent, and source/implementation limitation notes.

### Boundaries

Preserve all existing prerequisites, ten SEF6 modules, seven SEF7 modules, and seven required assessments in each course. All existing assessment obligations and prerequisite edges are retained; do not add another mandatory language, device, kernel, simulator or privileged inspection. SEF1, SEF2, SEF4, SYS1 and SYS10 contracts remain unchanged. Do not teach cache replacement algorithms, page-table arithmetic, TLB simulation, native assembly construction or kernel scheduling at this foundational level. Later courses retain their independently assessed specialist work.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages and decision |
| --- | --- | --- |
| Leave current contracts unchanged | No new evidence burden | Does not require the identified locality and process-memory transfer; not preferred |
| Extend the beginner SEF1 reference machine | Single pedagogical model | Adds mechanisms before programming and OS preparation, changes a deliberately bounded specification; reject |
| Teach all material in SYS1/SYS10 | Strong specialist depth | Leaves non-SYS graduates without assessed common transfer; retain specialist depth but not exclusive ownership |
| Integrate bounded traces in existing SEF6/7 investigations | Builds on actual source and process evidence, low tool burden | Preferred, subject to proportionate workload and independent review |

## 5. Impact assessment

### Existing courses and programs

SEF6 gains O17/O18, SEF7 gains O15, and each retains its current number of summative assessments. Update the SEF catalog graduate description and derived outcome total. Determine exact lesson boundaries by the [Curriculum Design Guide](../curriculum/DESIGN-GUIDE.md) rather than targeting a lesson count. Existing prerequisites and all other program contracts stay unchanged.

### Implementations

Consumers must represent the revised source identity and assessment successors when explicitly adopting a later curriculum. No Toolkit/Workspace release, export-schema change, dependency or paid environment is required by this proposal. Existing revision-pinned manifests and learner records stay intact.

### Evidence and status labels

The new outcomes require actual evidence; passing earlier AS2 contracts does not automatically establish the additions. SEF6 and SEF7 remain draft. Source checks and technical probes are not educational readiness evidence.

### Conformance, licensing and governance

No change to specification-wide conformance, licensing or governance rules. The public RFC decision and separate reviewed implementation must precede adoption.

## 6. Compatibility and transition

Document SEF6-AS2 → AS8 and SEF7-AS2 → AS8 explicitly. Preserve historical evidence under the exact earlier source revision. Search and reconcile current preparation references, assessment summary tables and test fixtures, including ranges that previously included AS2. Recount the SEF catalog from all eleven current course sources rather than relying on a stale total. Check actual predecessor work, criteria and evidence as well as assessment IDs; never weaken a regression to make a new count pass. Do not modify immutable release files or silently repin a consumer.

## 7. Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Overloaded C or Unix assessments | High | Use compact supplied trace cases and the same local fixture; no separate application |
| Confusing an ABI model with C guarantees | High | Declare target or teaching convention and identify optimization limits |
| Treating access patterns as measured cache events | High | Require independent address/line reasoning, not invented timing or hardware claims |
| Confusing fork with physical copying | High | Observe private-state behavior and distinguish possible implementation techniques |
| Unsafe process or memory experiments | High | Owned child, bounded wait, valid accesses only; supplied invalid mapping cases |
| Stale assessment IDs or counts | High | Reconcile all references and run full current-curriculum regression checks before merge |

## 8. Validation plan

Before implementation, inspect all required assessment summaries, cross-course and regression references, including previously hard-coded outcome totals. Compare every predecessor clause and mapping with its successor. Validate ordinal and prerequisite integrity and preserve all unrelated source. Independently solve a supplied nested call trace and two declared access sequences; test an unfamiliar changed stride and reject an invalid access by reasoning rather than execution. Execute an isolated nonprivileged private-state child example and verify the expected parent/child values and clean wait, with no claim about physical memory. Check supplied virtual-address/permission cases. Record actual technical validation and distinguish unrun checks.

Estimate incremental learner study, evidence preparation and review time, and test the proposal against the existing SEF6/7 workload ranges. No readiness claim before independent review and learner evidence. Run the full repository current-curriculum suite, SEF validator, inventory, links, Markdown, public boundaries, DCO, Toolkit and consumer workflows as applicable. Resolve any failed regression before merging binding implementation. The merged RFC 0007 validation repair in [PR #298](https://github.com/0xbuffdev/open-engineering-education/pull/298) is a separate prerequisite for a clean implementation baseline.

## 9. Open questions

Whether the bounded traces fit existing novice workload and review effort, and whether the two memory preparation objectives need distinct lessons after detailed source review. The separate SEF collaboration and capstone issue remains open. No learner or independent academic review evidence has yet been established by this proposal.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, recorded under delegated authority in [PR #299](https://github.com/0xbuffdev/open-engineering-education/pull/299#issuecomment-7314680017)
- **Rationale:** Establish common machine and address-space reasoning in the existing C and Unix investigations without expanding the beginner machine or duplicating SYS specialist work.
- **Conditions:** Preserve all predecessor obligations, prerequisites, course/module/assessment counts, historical evidence and draft labels; require full regression validation, independent review and measured learner effort. No release or readiness promotion is authorized.
- **Implementation pull request:** [PR #300](https://github.com/0xbuffdev/open-engineering-education/pull/300), merged 2026-12-01 at [`7a7c50a9ec80`](https://github.com/0xbuffdev/open-engineering-education/commit/7a7c50a9ec8017ebfcf54248f9dbee303524a5e3). The [current-curriculum workflow](https://github.com/0xbuffdev/open-engineering-education/actions/runs/46671518949) reported one historical-reference regression among 398 tests; follow-up validation and independent learner review remain separate.
