# RFC 0028 — Executable bounded search competence in AI3

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-03
- **Last updated:** 2026-12-03
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Align AI3's existing implementation outcome with its required search
assessment. Require one executable, bounded cost-sensitive graph-search
solver with independently checked path legality, cost, reopening and
resource-limit behavior. Reuse SEF4 foundations and the existing AI3
investigation; add no outcome, course, module, project or prerequisite.

## 2. Problem

At [reviewed source 0470376](https://github.com/0xbuffdev/open-engineering-education/tree/0470376db190cb65d41e32420c4dd2228efd79aa),
[AI3](../curriculum/AI/AI3.md) O5 explicitly requires implementation of
bounded deterministic auditable search. AS1 permits implementation **or**
inspection of a selected solver, with equivalent transparent traces.
AS2, AS3 and AS5 permit derivations/traces and AS7 allows any two
interacting mechanisms. Thus an otherwise valid portfolio can avoid
implementing cost-sensitive state-space search. Inspection establishes
analysis, not necessarily implementation of priority, stale-entry,
reopening and budget behavior. Modules 2 and 3 already teach these
mechanisms; no separate search course is needed.

[SEF4](../curriculum/SEF/SEF4.md) AS4/AS5 establish executable heaps,
priority queues and nonnegative shortest paths; AS8 under
[RFC 0006](0006-sef-formal-computational-reasoning.md) establishes
P/NP literacy, reductions, pseudo-polynomial cost and greedy/DP
counterexamples. [SEF11](../curriculum/SEF/SEF11.md) AS7 establishes
finite graph/proof/recurrence reasoning; [SEF8](../curriculum/SEF/SEF8.md)
and [AI2](../curriculum/AI/AI2.md) establish numerical foundations and
objective geometry, likelihood, differentiation and optimization.
Do not claim that these establish all advanced graph or complexity
theory or repeat them as new AI assignments.

[AI6](../curriculum/AI/AI6.md) uses finite state/action reasoning in
sequential decisions and [AI12](../curriculum/AI/AI12.md) uses explicit
planning and goal verification; [AI18](../curriculum/AI/AI18.md) AS3
requires executable spatial planning with physical constraints.
[AI20](../curriculum/AI/AI20.md) owns topology, spectral/walk and
message-passing methods, not spanning-tree construction. No concrete
current required AI task establishes a need for minimum spanning trees,
general approximation ratios, general streaming/online algorithms or
a new complexity-theory course. AI6's bandit regret is distinct from
arbitrary online competitive analysis. These remain specialist
investigation topics, not claims of full coverage.

## 3. Proposed change

### Instructional preparation

Retain AI3-O1–O17, all modules and existing lesson identities. In
Module 2 lessons 4–6 and Module 3 lessons 4–7, connect the existing
traces to one executable UCS/`A*` implementation. Learners may reuse
their assessed SEF4 heap and shortest-path code or an ordinary
standard-library priority queue. Implement the search policy and
state/cost bookkeeping themselves; a black-box search solver is not
equivalent implementation evidence. Explain stale queued entries,
improved paths, deterministic tie order, reopen policy, finite
expansion budgets and independently checked returned paths. Exercise
the reopening counterexample below and record expanded states and
frontier occupancy (entry count, not bytes). No new lesson required.

### Assessment contract

Replace AI3-AS1 with successor AI3-AS8, preserving O1–O5, the
original S1 fixture, all Work/Criteria/Evidence obligations and
review conditions. Update outcome mapping and all current references
to AS1, including AS7 and course completion references. Historical
decisions remain tied to the earlier course revision.

**Work addition:** In the same versioned investigation, implement and
execute one bounded priority-based state-space solver supporting
UCS (zero heuristic) and `A*` (declared heuristic). State the finite
state/edge contract, nonnegative costs, heuristic assumptions,
deterministic priority tie policy, goal-on-valid-pop rule, strict
cost improvement, path reconstruction, stale-entry rejection and
reopening on improvement when needed. Reject malformed input,
negative/nonfinite costs and invalid heuristic values; distinguish
verified goal, exhausted finite search and budget stop. A budget
stop is not proof of unreachability or optimality. Count non-goal
valid expansions, including re-expansion; stale pops do not count
as expansions. Set a finite expansion limit and report peak queued
entries, explicitly distinguishing entries from unique states and
bytes. A goal may be returned on valid pop without expanding it
under that convention. Include the original S1 oracle.

Use the following additional finite directed fixture (all edges
listed; successor order as written):

- S to A: 3; S to B: 1.
- A to G: 3.
- B to A: 1; B to G: 10.
- G has no outgoing edges.
- Heuristic h(S)=0, h(A)=0, h(B)=4, h(G)=0.

Independently enumerate simple paths: S-A-G costs 6, S-B-A-G
costs 5, S-B-G costs 11. The heuristic is admissible (true remaining
costs S=5, A=3, B=4, G=0), but inconsistent on B to A
because 4 exceeds 1+0. With priority ordered by f, then g, then
insertion sequence, the correct `A*` expands S(0), A(3), B(1),
A(2), then pops G at cost 5. The deliberately defective
never-reopen variant returns cost 6. Zero-heuristic UCS expands
S(0), B(1), A(2), skips the stale A(3) entry and pops G at cost 5.
For this lazy-heap implementation the correct `A*` frontier peak is
2 entries and UCS peak is 3; equivalent different queue
implementations must declare their conventions and independently
check their own traces, not fabricate those counts.

Execute both correct policies and one deliberately defective
closed-list variant. Verify path legality and cost independently
using the finite enumeration, show why the defect occurs and
restore correct behavior. Run a one-expansion budget case that
cannot establish a solution; include an exhausted unreachable
case and a stale-entry case. For a separate changed-cost or
heuristic case, predict expected cost or justified limits before
execution; preserve existing overestimate/inconsistency teaching
and negative-case criteria. An overestimating heuristic must not
be claimed to guarantee optimality solely from a successful run.
Compare actual expansions and peak entries for the two valid
policies; explain how graph representation, branching, reachable
states, duplicate entries and reopenings constrain resource claims.
Finite counts do not prove a general time/space bound or a universal
speed advantage.

**Criteria addition:** Executable learner-authored search control
passes independent legal-path and optimum oracles for S1 and the
new fixture; both correct policies return cost 5 in the latter.
A never-reopen failure is reproduced and correctly diagnosed,
and the repaired search re-expands A on an improved path. Stale
entries do not become new expansions or incorrect goal evidence.
Invalid inputs, exhausted search and budget stops have distinct
observable behavior. Counts follow a declared consistent policy;
comparison separates actual results from general guarantees.
Inspection alone cannot satisfy O5's implementation requirement
in AS8. Preserve all earlier reasoning and other assessment
obligations; no required MST or general complexity proof is added.

**Evidence addition:** Runnable search source, setup/commands and
fixture data, independently derived cost/path and heuristic checks,
normal and defective expansion traces with resource counts,
changed-case prior prediction, budget/exhaustion/invalid cases,
repair and regression tests, and attributable reviewer defense.
Use the same artifact in AS7 where appropriate; do not require
an additional integrated project.

## 4. Alternatives considered

| Alternative | Advantages | Limitations | Decision |
| --- | --- | --- | --- |
| Preserve inspection-only option | No additional effort | Does not establish O5 implementation in the required search contract | Reject |
| Reuse SEF4 implementation alone | Avoids repetition | Does not test heuristic-specific reopening and bounded AI state search | Reject as sole evidence |
| Add broad graph/theory course | More specialist breadth | No established required task or prerequisite justification | Reject |
| Strengthen existing search assessment | Direct O5 evidence; reuses prior code | Incremental coding and review effort | Prefer |

## 5. Impact assessment

AI3 retains seventeen outcomes, eleven modules, 76 lessons, seven
required assessments and AI1 as its direct prerequisite. AS8
succeeds AS1; no new summative assessment is added. The current
AI6, AI12, AI18 and AI20 admission and evidence contracts remain
unchanged. The 18–24-week estimate remains provisional pending
actual measured incremental learner/reviewer effort.

No spec schema, Toolkit implementation, licensing, accreditation
or course status change is required. Implementations that carry
course assessments must distinguish revision-specific AS1 and AS8
evidence. No assessment pass is inferred from a reference experiment.

## 6. Compatibility and transition

The new AS8 evidence condition is material; prior AS1 decisions
remain valid only for the source/spec revision actually assessed.
A historical pass is not automatic proof of the new implementation
criterion. Governed equivalence must independently demonstrate
all successor clauses using attributable evidence. No destructive
rewrite of historical records.

## 7. Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Duplicating SEF4 | Unnecessary effort | Reuse priority queues and prior Dijkstra code; focus on new heuristic behavior |
| Incorrect optimality claim | Invalid AI reasoning | Independent finite oracle and explicit heuristic/termination conditions |
| Resource counts conflated with memory bytes | Misleading performance claim | Record queue-entry convention and qualify measurements |
| Added workload | Unknown learner/reviewer cost | Reuse one artifact; measure incremental work in existing trials |

## 8. Validation plan

A local Python standard-library reference experiment executed the
additional fixture: `A*` with reopening returned cost 5 after four
non-goal expansions, peak 2 entries; never-reopen returned cost 6;
UCS returned cost 5 after three expansions, peak 3 entries and one
stale pop; a one-expansion budget produced a budget stop.
This is technical reference evidence, not learner validation,
a full test suite, proof for all graphs or a readiness decision.

Before implementing, record steward decision and resolve any
predecessor scope review requirements. A separate implementation
PR must update AI3 lessons, successor assessment and mapping,
revision history and any affected current references. Verify
original criteria are preserved, counts and prerequisites unchanged,
source export and inventory, Markdown/link checks and public
boundaries; independently replay the fixture, malformed/unreachable,
changed and budget cases. Measure actual learner setup, coding,
debugging, explanation and reviewer time under accessible CPU-local
conditions before claiming workload feasibility. No required
paid solver, external data, cloud or hardware.

## 9. Open questions

Actual incremental workload, qualified independent assessment
feasibility and specialist graph/theory scope remain unverified.
These do not justify assuming full advanced-algorithm coverage.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/354#issuecomment-7375769682))
- **Decision date:** 2026-12-03
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Require independently verifiable learner-authored search control to satisfy AI3-O5, retaining prior reasoning and assessed SEF foundations.
- **Conditions:** Preceding data-ownership clarification merged on main; preserve all existing outcomes, six other assessments, lesson and module identities, AI1 entry and free local access. Independent academic acceptance and measured learner/reviewer feasibility remain separate. No release, repin or readiness promotion.
- **Implementation pull request:** [#355](https://github.com/0xbuffdev/open-engineering-education/pull/355) merged at `d979c97fe8bc6697a56b72b37c62579abe12dd20`. All eight reported post-merge workflows passed; independent academic and learner validation remain separate.
