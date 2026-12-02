# RFC 0020 — Comparative storage-model selection in APP4

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-02
- **Last updated:** 2026-12-02
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Assess a bounded choice among relational, document, key-value, graph and time-series representations of the same application domain within APP4's existing relational design work. Preserve actual relational implementation, SQL, constraints, concurrency, migration, authorization and recovery evidence. Require reasoning about alternatives, not implementation mastery of five database engines.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/21a53c1e79c8b7a1541be49975109a5c3bb9d120), [APP4](../curriculum/APP/APP4.md) O1/O2 and AS1 require relational domain design, normalized schema, enforceable constraints and actual SQL. AS2–AS6 establish substantial practical relational mastery. Neither O1 nor O2 requires comparing different data models. Relational normalization, a query over timestamped rows, or an index decision does not establish comparative model selection.

[SEF2's common data literacy](0016-sef-common-data-literacy.md) distinguishes domain meaning from nested and identifier-linked representation; it is preparation rather than database selection competence. [APP5](../curriculum/APP/APP5.md) O7/O8 assess real cache and file/object-style boundaries. [APP8](../curriculum/APP/APP8.md) O7/O8/O14 assess measured caching, relational scaling and architecture trade-offs. These later competencies neither substitute for comparative selection nor need to be repeated here.

The [ACM/IEEE-CS/AAAI CS2023 report](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm), Data Management knowledge area, includes nonrelational data approaches alongside relational models. The [Azure Architecture Center data-model comparison](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models) illustrates differing access patterns and trade-offs; its cloud product recommendations are not course requirements. The bounded depth is modeling, predicting behavior and defending selection, not administration or distributed storage specialization.

## 3. Proposed change

### APP4 — explicit learning outcome

Retain every existing outcome unchanged. Add:

- **APP4-O13:** Compare relational, document, key-value, graph and time-series representations of a bounded application workload; predict relevant read and update behavior against independently specified domain constraints, identify consistency, authorization, failure/recovery and operating trade-offs, and justify a storage-model choice while distinguishing implemented evidence from unexecuted alternatives.

Map O13 in Module 2 and the successor to AS1. Clarify the overview that actual relational engineering remains the primary implementation while bounded comparative selection is also assessed.

### Instructional preparation

After Module 2's existing lesson 5, add one focused lesson:

**Choose a data model from the workload** — Represent the same small domain as relations, documents, key-value entries, nodes/edges and timestamped events or measurements. Compare identity, relationship/query shape, update boundaries, constraint enforcement, duplication, consistency and recovery using independently predicted results. Distinguish a logical representation from an engine's actual guarantees; explain when a relational design remains sufficient and when another model might help. No alternative server installation or separate application is required.

### Assessment contract

Replace APP4-AS1 with **APP4-AS7** (relational model, integrity design and comparative storage selection). Retain all predecessor outcomes, Work, Criteria and Evidence clauses, and add O13.

- **Work addition:** Reuse the fictional shared-inventory or lending brief, existing synthetic records and relational implementation. Describe one bounded workload with an identity lookup, a relationship query, an authorized invariant-preserving update and a time-window question. Independently specify expected results and an invalid or conflicting update, including the expected preserved state. Provide a compact representation of the same facts for each of the five models: relational tables, documents, key-value entries, nodes/edges and timestamped facts. For each, show the access path or query shape needed for the workload (textual pseudocode is acceptable for alternatives), where the authoritative data and identities live, and how duplicate or invalid updates, constraints, consistency, authorization, failure and recovery would be handled or remain unsupported. Compare plausible read/write amplification, indexes or access paths, upkeep and recovery complexity with explicit assumptions. Use actual SQL results for the relational design; alternative representations may be manually traced or expressed in a supplied fixture. Justify one primary storage choice for this workload, including when a specialized derived representation could be useful and the limits of the evidence. No requirement to implement or deploy alternative engines; no cloud service.
- **Criteria addition:** All five representations preserve the relevant domain facts and stable identities or identify a concrete limitation; the comparison addresses the same independently specified workload and expected results, not a list of generic advantages. The learner identifies a meaningful trade-off for each and traces at least one valid read and the invalid/conflicting update against the chosen primary model and one contrasting model. Explain where constraints and authorization are enforced, what is authoritative, what could become stale or duplicated, and how failure/recovery and operating assumptions affect the decision. The relational implementation still satisfies every original AS1 criterion. Do not infer actual consistency, transaction, performance or recovery guarantees from diagrams, simulated traces or a model name; version-specific engine claims need inspectable sources or actual observations. A justified relational-only choice can pass.
- **Evidence addition:** Extend the existing design record with a small five-model comparison, representation sketches or records, common workload and independent expected-result/invariant table, actual SQL evidence, contrasting trace, source/assumption and limitation notes, and justified selection. Link original schema and tests rather than duplicate them; label every unexecuted alternative. No separate summative submission.

For example, a lending fixture may contain two borrowers, items, loans and dated loan events. A lookup by item ID, active-loan relationship query, rejected double-loan and loans in a stated time interval share one independent oracle. A key-value representation may require an additional index or atomic update mechanism; a document representation may duplicate borrower/item information; a graph may favor traversal; timestamped facts may favor interval queries but need separate current-state reasoning. These are hypotheses to test or qualify, not universal restrictions on database engines.

Retain AS2–AS6 unchanged apart from current successor references. AS6 continues to establish actual integrated relational mastery; it does not replace the new AS7 decision. No new competency in APP5 or APP8 is required. No wider data-engineering pathway is adopted.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Keep relational-only assessment | Strong existing practical foundation, no incremental effort | Learner can pass without comparative model selection | Reject for this gap |
| Require five implemented databases | More direct engine experience | Substantial setup, duplicated projects and specialist operational scope | Reject |
| Move comparison to APP8 | Rich architecture context | Delays initial data-model choice and conflates logical models with scaling | Reject as primary owner |
| Integrate a shared-workload comparison into AS1 | Explicit measurable selection with existing domain and SQL evidence | Adds limited reasoning and review effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

APP4 retains twelve modules and six required assessments. One lesson raises the reviewed count from 63 to 64, and O13 raises outcomes from twelve to thirteen. AS7 succeeds AS1. Current APP4 prerequisite, duration, draft status, course identity and downstream prerequisites remain unchanged. APP's current 21 courses and all other programs retain their structure.

Estimated incremental effort: 1–2 focused hours preparing representations and comparing the common workload, 1–2 hours extending the existing assessment evidence, and 15–30 minutes of reviewer effort. These are unmeasured planning estimates; limit the comparison to the same small fixture and do not require implementation of alternatives. Independent calibration and learner evidence remain necessary.

### Implementations

The same course format remains sufficient. On a separately approved release, update derived views, assessment identities, outcome mappings and resource/evidence references. No new database product, dependency or provider account is required.

### Evidence and status labels

The successor requires additional evidence at its own revision. No learner achievement or status promotion is established by source changes. Alternative-model reasoning is not evidence of specialist database-engine proficiency.

### Conformance

No global conformance or evidence rule changes. Completion at the new revision must include the actual successor requirements and all retained assessments. Existing historical decisions remain revision-bound.

### Licensing and governance

No changes. Use synthetic records, lawful references and freely available tools.

## 6. Compatibility and transition

AS7 is a material successor to AS1. Update the assessment summary, current required assessment declaration, introductory completion text, Module 12 and AS6 references and any current evidence index so they identify AS7 and AS2–AS5 as prior decisions, and AS7 plus AS2–AS6 as the six current required decisions. Preserve historical AS1 decisions and signed artifacts; governed equivalence must establish the new competency, not merely rename a past result. Keep original outcomes O1–O12 and their mappings intact. No release, repin or readiness promotion follows automatically.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Shallow vocabulary-only comparison | Defeats the competency | Shared workload, explicit oracle and contrasting trace |
| Inflated engine claims | Misrepresents competence | Label representations, simulations, sources and actual SQL separately |
| Assessment congestion | Material in an intensive course | One compact fixture, existing record and no alternative deployment |
| Weakened relational depth | Unacceptable | Retain every actual SQL, constraint, security and recovery obligation |
| Broken revision or source links | Can invalidate validation | Explicit successor ID and fixture/export regressions |

## 8. Validation plan

Following acceptance, verify original outcome texts and prior assessment clauses against the exact reviewed revision; confirm O13 is taught and assessed, six current assessment IDs and mappings are coherent, and all active references use AS7 rather than AS1. Update APP-specific regressions for stable nonconsecutive IDs, required comparison/trace clauses and actual relational evidence. Exercise a compact illustrative oracle for the shared workload and a rejected update; distinguish any paper or synthetic trace from engine execution. Run current curriculum, APP integrity, full regression, inventory, Markdown, links, boundaries and applicable Toolkit/consumer checks. Preserve valid RFC link targets in isolated fixtures.

Independent academic/assessment review should challenge a design with a changed access pattern or stricter write invariant and require an evidence-backed revised selection. Learner and reviewer effort and accessible local resource feasibility remain separate gates.

## 9. Open questions

Actual incremental effort and consistency of assessor judgments remain unmeasured. Deeper document, graph, time-series, distributed storage or data-pipeline engineering requires distinct role and preparation decisions, not expansion of this exercise.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/330#issuecomment-7338928152))
- **Decision date:** 2026-12-02
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Assess bounded comparative model selection with a shared domain and independent oracle while retaining actual relational engineering.
- **Conditions:** Preserve actual relational mastery, existing assessment obligations and historical evidence. No release, repin or readiness promotion.
- **Implementation pull request:** Submitted separately; merge evidence pending.
