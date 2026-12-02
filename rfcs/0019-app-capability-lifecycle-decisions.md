# RFC 0019 — Application capability selection and lifecycle decisions

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-02
- **Last updated:** 2026-12-02
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Require one evidence-based build-versus-adopt decision about a bounded application capability within APP8's existing architecture, security and cost assessment. Compare internal implementation with an existing library, reusable component or externally supplied service, including integration, support, ownership and exit costs. Retain the current project, actual performance and security work, and specialist elective boundaries.

## 2. Problem

The reviewed [public source revision](https://github.com/0xbuffdev/open-engineering-education/commit/7823623bc38e797478262d68a7e697cf70346d7b) contains substantial related competency:

- [SEF9](../curriculum/SEF/SEF9.md) O25/O26, implemented under [RFC 0013](0013-sef-professional-process-resource-reasoning.md), establishes common process, effort, accountability and resource reasoning.
- [APP5](../curriculum/APP/APP5.md) evaluates actual cross-layer migration, compatibility and repair; [APP6](../curriculum/APP/APP6.md) evaluates risk-based quality and handoff. These remain applied prerequisites, not additional assignments.
- [APP8](../curriculum/APP/APP8.md) O14 requires quantifying performance, resilience, maintenance, operational ownership and marginal resource costs across two designs. AS5 requires staged architecture migration and compatibility. AS6 compares capacity and resilience options and includes provider responsibility; Module 14 teaches cost and support burden. A learner can nevertheless pass these criteria using two internally developed designs without comparing development with adoption of an existing capability, or examining a dependency's support and exit obligations.
- [APP9](../curriculum/APP/APP9.md) O14/O15 and AS6/AS7 already require product/architecture alternatives, justified decisions and responsible handoff. Entry requires independently assessed APP8 completion or governed equivalence. A second mandatory procurement exercise is not justified.
- [APP16](../curriculum/APP/APP16.md) O5/O8/O14/O15/O16 owns deeper platform lifecycle, service catalog, migration and platform value. It remains elective.

The IEEE Computer Society's [SWEBOK v4 knowledge-area outline](https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics) identifies acquisition and supplier contract management within engineering management and decision-making within engineering economics. The [GOV.UK technology selection guidance](https://www.gov.uk/service-manual/technology/choosing-technology-an-introduction) discusses building and obtaining existing components; its [technical lock-in guidance](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud) explains switching costs and exit planning. These are disciplinary and practice references, not OEE procurement rules or requirements to use a cloud provider. The bounded competency is technical selection and lifecycle reasoning, not enterprise purchasing authority.

## 3. Proposed change

Keep all sixteen APP8 outcomes unchanged: O14 already expresses the capability and the gap concerns its required demonstration. Keep all fifteen modules, seven assessments, prerequisites and existing project. Preserve the predecessor assessment requirements and actual local tests.

### Instructional preparation

In APP8 Module 14, after lesson 5 and before the sensitivity/decision lesson, add one focused lesson:

**Build, adopt or combine: capability selection and exit** — Compare an internally implemented capability with a reusable library, component or supplier option against the same workload and interface. Account for acquisition, integration, maintenance and transition effort over a stated horizon; identify data and access boundaries, ownership, licensing/support evidence, failure response and a realistic replacement or retirement condition. Distinguish actual observations from sourced facts and estimates. Apply the existing cost-sensitivity and migration concepts, not a separate procurement project.

### Assessment contract

Replace APP8-AS6 with **APP8-AS8**, retaining every predecessor outcome mapping and Work, Criteria and Evidence requirement. Add the following to the corresponding existing clauses and update the summary table. Preserve AS5 actual migration evidence and AS7 independent defense.

- **Work addition:** In the same APP5/7/8 product, choose one bounded capability relevant to the existing capacity, resilience or operating decision. Compare a feasible internal implementation with an existing reusable or externally supplied option under the same functional, security, reliability and operating constraints. A combined approach may be considered. Record inspectable sources for the alternative's version, support and licensing or service terms; state unknowns rather than invent commitments. Extend the existing cost model with a common horizon, acquisition/integration, upkeep and plausible switching or retirement effort, with units and a sensitivity case. Assign responsibility for upgrades, incidents, data and access control. Describe how a replacement or retirement would preserve authoritative state, compatible consumers and safe recovery, reusing AS5 evidence when relevant. Record a justified build/adopt/retain decision and a revisit trigger. Use actual observations from the current product and lawful documentation, a free local component or a clearly labeled supplied fixture for the alternative. No second implementation, paid account, actual purchase, supplier interview or enterprise environment is required.
- **Criteria addition:** Both options address the same bounded capability and acceptance conditions; compare actual, documented and modeled evidence without conflating them. Costs and effort have consistent units, horizon, assumptions and a sensitivity case. Responsibilities and dependency limits are explicit, including who responds to failure and maintains security and data integrity. The proposed exit identifies affected interfaces/state, verification and safe rollback or forward-repair limits. A conclusion is justified by the comparison, including retention where warranted, not the cheapest initial price alone. Unsupported supplier guarantees, fabricated prices or unexecuted migrations presented as observed fail this added criterion. All original AS6 security, SLO and measured-cost criteria remain required.
- **Evidence addition:** Extend the existing ADR and numerical cost/sensitivity artifact with the capability/options matrix, source/version and licensing/support provenance, ownership and lifecycle/exit assumptions, relevant existing tests, decision and revisit trigger. Mark unexecuted alternatives and unresolved constraints. No separate summative submission.

For example, compare an existing local job-processing capability with a compatible maintained reusable component against the same durable-intent, retry, privacy and recovery requirements. Use documented or supplied versioned information about the alternative; no claim that it was deployed or benchmarked unless that work actually occurred. A dependency without the required guarantees may be rejected with evidence. A favorable cost estimate never overrides the mandatory real state and security checks.

APP9 retains its existing outcomes and assessments. Its entry and reference-first defense can use the new APP8 assessment decision at its actual revision; no repeat exercise is mandatory. APP16 retains specialist lifecycle and supplier/service-management depth. No program, course or prerequisite change is proposed.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain current APP8 requirements | No incremental effort; strong existing cost and architecture evidence | Build/adopt comparison and exit responsibility can be omitted | Reject for the bounded gap |
| Add a mandatory procurement course or require APP16 | Greater organizational breadth | Duplicates existing preparation, expands core and specialist workload | Reject |
| Add a second implemented system or supplier exercise | More direct comparison data | Requires duplicate work or external access and may be irrelevant to the product | Reject |
| Extend one existing ADR, cost model and assessment | Makes the capability observable in the existing project | Adds limited preparation and review time | Prefer |

## 5. Impact assessment

### Existing courses and programs

APP8 retains sixteen outcomes, fifteen modules and seven required assessments; the proposal adds one lesson (105 to 106 if the reviewed lesson inventory is retained). AS8 succeeds AS6. All 76 current course identities and APP's thirteen predecessor courses for the capstone remain unchanged. APP9, SEF, APP16 and the catalog need no changed requirement.

Estimate 1–2 focused hours for preparation/comparison and 1–2 hours to extend the existing decision and evidence, plus 15–30 minutes of reviewer effort. These are unmeasured incremental estimates, not revised course duration, academic credit or proof of feasibility. Reuse the existing cost model and AS5 evidence to avoid double work. Reconsider scope if trials show excessive effort or inaccessible alternatives.

### Implementations

Tooling, Workspace and instructional providers can continue using the same course format. On a separately approved source revision and release, reconcile assessment identities, source-derived views, resource links and evidence mappings. No paid service or provider-specific integration is necessary.

### Evidence and status labels

New assessment evidence is required only at the new source revision. No status promotion or learner achievement is established. Actual learner effort, access and assessor calibration require separate evidence.

### Conformance

No specification, schema or general conformance rule changes. A learner assessed under the new APP8 contract must meet its actual criteria, not merely present an old AS6 pass.

### Licensing and governance

No license, contribution or governance policy changes. Respect actual third-party rights and data boundaries. Do not require access to private supplier records or negotiation.

## 6. Compatibility and transition

The new assessment contract is materially stronger; retain AS6 as the historical predecessor and assign AS8. Record the predecessor/successor relationship in the source revision note and replace current references to AS6, including Module 15 and AS7 reuse, completion summary and inclusive range wording, with unambiguous current IDs (AS1–AS5 and AS8 where referring to prior assessments; AS1–AS5, AS7 and AS8 for all required assessments). Do not rewrite historical assessments, signed curriculum artifacts or past completion decisions. Equivalent prior evidence follows the existing public evidence rules. No release, repin or transition date is authorized by this proposal.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Duplicate workload | Material in an already intensive course | One existing capability and ADR; no second implementation |
| Unsupported commercial claims | Can invalidate the decision | Versioned sources, explicit assumptions and limitations |
| Confusing retirement plan with tested migration | Threatens evidence validity | Label the plan and reuse actual AS5 verification only where applicable |
| Specialist platform overlap | Can inflate core scope | Retain APP16 boundaries |
| Historical evidence mismatch | Can affect learner records | New assessment ID, explicit revision linkage and consumer checks |

## 8. Validation plan

After steward acceptance, implement in APP8 and applicable regressions, with an exact source comparison. Confirm all sixteen outcome texts, prerequisite metadata, seven required assessment mappings and original assessment clauses remain intact apart from successor references and the stated additions. Validate the lesson sequence, assessment summaries, evidence linkage and current ID references. Add focused regression tests for the successor mapping and for missing required comparison/exit evidence in the published contract; do not equate text checks with learner competence. Run applicable curriculum, inventory, Markdown, links, public boundaries and Toolkit/consumer validation on the exact merged revision.

For educational review, challenge a sample decision with changed support cost or a dependency failure. Require a recalculated comparison and reasoned exit decision without compromising the existing system's real acceptance constraints. Reject an unsupported supplier claim or a hypothetical migration represented as tested. Obtain independent disciplinary and assessment review and actual learner/reviewer effort before stronger readiness claims.

## 9. Open questions

Actual incremental learner effort, availability of suitable free alternatives and independent assessor consistency remain unmeasured. Review whether the proposed bounded scope suffices for application engineering without claiming specialist procurement competence.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/326#issuecomment-7338573166))
- **Decision date:** 2026-12-02
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Integrate a bounded capability-selection and exit decision into APP8's existing evidence without duplicating APP9 or expanding the core.
- **Conditions:** Preserve existing actual assessment obligations, historical evidence and independent verification requirements. No release, repin or readiness promotion.
- **Implementation pull request:** [PR #327](https://github.com/0xbuffdev/open-engineering-education/pull/327), merged at `bfe0e03cbb33b5a4fb3637ecdf40d600fcf6823a`. Independent review and measured learner feasibility remain separate.
