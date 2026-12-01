# RFC 0010 — Shared concurrency literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #270](https://github.com/0xbuffdev/open-engineering-education/issues/270) (related maintenance scope; not approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Establish a bounded, observable shared concurrency competency in SEF7. Preserve its Unix interface progression and seven summative assessments. Extend its existing coordination investigation with one small, local synchronization repair and independent progress reasoning. Do not require a new application, course, module, language, specialist memory model, or asynchronous runtime.

## 2. Problem

At [reviewed source 57bc370dce6e](https://github.com/0xbuffdev/open-engineering-education/tree/57bc370dce6e8ce45b0be7df74a4f0b5ab397400), the following contracts distinguish already required competence from the proposed common exit capability:

| Owner | Established evidence | Remaining boundary |
| --- | --- | --- |
| [SEF5](../curriculum/SEF/SEF5.md), O7 and AS2 | Controlled clock/order and independent test isolation | Test nondeterminism is not a shared-state synchronization protocol; do not require later SEF7 preparation here |
| [SEF7](../curriculum/SEF/SEF7.md), O3/O4/O7/O9/O15, AS4/AS6/AS8 | Owned child lifecycle, pipe EOF, finite nonblocking I/O and process-private memory | No explicit required thread/shared-state invariant repair or deadlock/starvation distinction |
| [APP18](../curriculum/APP/APP18.md), O8 | Event-loop and promise ordering | Preserve applied asynchronous JavaScript behavior |
| [APP21](../curriculum/APP/APP21.md), O3/O4/O8/O11 | Bounded asynchronous I/O, scheduling, cancellation and service tests | Preserve runtime-specific ownership and progress evidence |
| [APP8](../curriculum/APP/APP8.md), O3/O5/O6 | Admission, queue limits, overload fairness and durable work | Preserve production service depth |
| [SYS3](../curriculum/SYS/SYS3.md), O1–O12 | Shared-state invariants, synchronization primitives, atomic order, progress and real concurrent components | Preserve specialist depth, including memory ordering, measured contention and unfamiliar failure defense |

[CS2023 OS core](https://csed.acm.org/os-cs-core/) identifies threads, races, critical sections and progress failures as common knowledge. [CS2023 FPL core](https://csed.acm.org/fpl-cs-core/) includes concurrent execution and coordination models; [PDC core](https://csed.acm.org/pdc-cs-core/) includes coordination and ordering errors. These support bounded shared literacy rather than requiring the full specialist course of every learner. The missing explicit criterion is a source-contract observation, not a measured learner deficiency.

## 3. Proposed change

Add `SEF7-O16`:

> Distinguish concurrency, parallel execution, process isolation, shared thread state and cooperative asynchronous work; predict a bounded shared-state ordering failure, implement and verify a synchronization repair protecting an explicit invariant, and reason about deadlock, starvation and the limits of observed progress.

Prepare this competency in existing Module 4, after the established two-child pipe and EOF mechanism. Extend the module title to include bounded coordination without changing its existing pipe responsibilities. Add separate focused lessons for:

1. Process/message passing versus threads/shared state, and concurrency versus parallel execution or asynchronous waiting.
2. Interleaving, compound state transitions, critical sections and the distinction between a C data race and a higher-level logical race.
3. POSIX mutex ownership, critical-section scope, thread lifecycle and independent invariant testing.
4. Wait-for cycles, consistent lock ordering, starvation and bounded observation; distinguish finite progress evidence from a universal guarantee.

Retain the current eight pipe lessons and all preparation obligations. Introduce the thread fixture only in a separate executable after the single-threaded fork/exec preparation; do not fork a multithreaded process, extend the capstone, or require a new module.

Replace `SEF7-AS4` with successor `SEF7-AS9`. Preserve all original two-child pipeline Work, Criteria and Evidence and O1/O2/O3/O7/O11/O12 mappings. Add O16 and a compact related coordination investigation using the same local C/POSIX environment and existing evidence package:

- Predict the correct final state of two workers updating a small shared counter or equivalent invariant. Use a controlled, defined-behavior ordering to expose a lost update (for example, separate C11 atomic loads/stores with a barrier between load and store). Do not execute an intentionally unsynchronized conflicting non-atomic C access or rely on a sleep to reproduce a race.
- Repair the entire compound update with a mutex or justified equivalent synchronization. Run the repaired fixture with actual workers, independently expected values for at least two bounded input cases, checked creation/join/cleanup and an enclosing finite harness. Remove or relocate any faulty scheduling gate that would itself deadlock inside the repaired critical section. Record the observed failure and repaired results, not just a proposed fix.
- Interpret a supplied or drawn two-lock wait-for cycle and a separate starvation schedule; justify a consistent acquisition order and identify the remaining fairness or scheduling assumptions. Distinguish nonblocking readiness and asynchronous task scheduling from mutual exclusion; no intentionally hanging production process or requirement to prove starvation freedom.

Evidence adds the small source diff, independently calculated invariant and cases, before/after observations, ownership/cleanup and progress reasoning to the existing AS4 evidence package. A count reaching the target once is not proof of general thread safety. An external grader, sanitizer, paid service, extra language, or specialist memory-order proof is not required. Use the current C11/POSIX environment with documented thread support and compilation options (for example, `-pthread`); no external network or privilege. No change to SEF5, SEF6, APP or SYS contracts.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Leave the current contracts unchanged | No new workload | Pipe EOF and private process memory do not establish shared-state repair | Reject |
| Add a concurrency course or require SYS3 | Full specialist depth | Extra prerequisite burden and redundant scope | Reject |
| Add the competency to SEF5 or the graduation capstone | Familiar application/test context | Premature OS preparation or overloaded integration | Reject |
| Extend the current SEF7 coordination investigation | Concrete local evidence after process preparation | Additional focused teaching and reviewer effort | Preferred, subject to verification |

## 5. Impact assessment

One new outcome and one successor assessment ID; seven existing modules and seven required assessments remain. No new project, course, prerequisite, required technology beyond the declared local C/POSIX environment, or graduate specialization. Update the SEF7 scope, instructional/assessment crosswalk, history, program catalog totals and relevant regression tests. Existing course status remains draft; no readiness promotion, licensing, governance or general conformance-rule change. Consumers of current course contracts need the new ID and mapping only when adopting a future separately approved immutable release. Do not repin historical material.

## 6. Compatibility and transition

Preserve every predecessor obligation and stable prior outcome. Record AS4 → AS9 in revision history; check current references separately from fully qualified historical identifiers. Earlier evidence remains revision-scoped and does not automatically establish O16. Update the graduate description and catalog counts from actual source. Do not alter historical artifacts or introduce a compatibility reader.

## 7. Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Undefined behavior or nondeterministic reproduction | Invalid evidence | Defined-behavior staged update, independent expected state and a finite harness |
| Confusing concurrency with parallelism or fairness | Overstated competence | Separate schedule reasoning from actual observed execution and progress |
| Overloading existing AS4 | Extra novice/reviewer effort | Small related fixture, reuse evidence package, estimate and observe incremental effort before readiness |
| Accidental deadlock in repaired fixture | Hung local test | No gate inside mutually exclusive section; check lifecycle and enforce timeout |
| Regressions in source or consumers | Incorrect completion mapping | Preserve predecessor, inspect cross-references, recount catalog, run current and historical regressions |

## 8. Validation plan

Inspect predecessor outcomes and the complete assessment text; verify preparation order, all seven required assessments, current/historical references, course and program totals and meaningful negative mapping mutations. Test the bounded fixture against independent expected state, including incorrect update, corrected state and two bounded input cases. Check actual worker joins and failure/timeout behavior; do not interpret a controlled logical race as a C data race or a finite test as general proof.

A preliminary isolated technical probe was actually compiled using Debian GCC 14.2.0 with `cc -std=c11 -Wall -Wextra -Wpedantic -Werror -pthread` and run under a five-second timeout: two workers loaded the same atomic counter before either stored, producing 1 instead of the independently expected 2; mutex protection produced 2 and both workers joined. This single synthetic probe is neither a complete acceptance test nor learner evidence. The proposed multiple-input, failure-path and reviewer checks remain outstanding.

Run the complete current-curriculum, SEF integrity, inventory, Markdown, link, DCO and applicable Toolkit/consumer checks before merging implementation. Require independent academic review and actual learner/reviewer workload evidence for readiness decisions; record estimates separately from observed time. Implementation requires a separate reviewed PR; no learner validation is claimed. A subsequent local GCC 14.2.0 probe using the same flags and timeout tested increments 1 and 3: faulty results 1 and 3 versus independently expected 2 and 6, repaired results 2 and 6; all workers joined and barrier/mutex destruction succeeded. Failure injection and independent learner/reviewer evidence remain outstanding.

## 9. Open questions

Whether the extra coordination investigation fits the existing SEF7 pacing, whether the thread environment is accessible for actual learners, and whether additional instructional splitting is justified by observed novice difficulty. Do not assume POSIX thread support on every learner host or universal timing behavior.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/304#issuecomment-7315839214)
- **Rationale:** Establish observable shared-state synchronization and progress reasoning in existing SEF7 coordination work while preserving specialist depth and every predecessor obligation.
- **Conditions:** Preserve scope, counts, prerequisites and historical evidence; require separate reviewed implementation and full current-curriculum and applicable hosted checks. Independent review and actual learner/reviewer workload remain outstanding. No release, repin, status promotion or audit closure authorized.
- **Implementation pull request:** [PR #305](https://github.com/0xbuffdev/open-engineering-education/pull/305), merged at `c47d3969a5e2d039b05598f7ba47df50c5bd94a8`. Markdown, links, DCO, publication boundaries, curriculum inventory and SEF integrity passed on the PR head. Current-curriculum regression was running and three Toolkit/consumer workflows were queued at inspection; full validation and independent review remain outstanding.
