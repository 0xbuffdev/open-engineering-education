# RFC 0013 — Professional process, estimation and resource reasoning in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #273](https://github.com/0xbuffdev/open-engineering-education/issues/273) (related scope; not approval or closure)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Teach and assess bounded workflow selection, revisable effort estimates, organizational decision authority and resource-cost reasoning in SEF9 using the existing CSV-export feature and professional review. Retain all existing SEF5 quality and SEF10 graduation evidence. No new course, module, assessment count, project, live service or management credential.

## 2. Problem

At [reviewed source 6ef4c9421b94](https://github.com/0xbuffdev/open-engineering-education/tree/6ef4c9421b94a55d68d181ce719f5695972d9aad), the following contracts already provide substantial professional preparation:

| Owner | Established evidence | Remaining boundary |
| --- | --- | --- |
| [SEF5](../curriculum/SEF/SEF5.md), O12/O15, AS8/AS9 | Risk-based tests, maintenance, causal repair and review | Keep actual quality evidence; a passing test does not establish project effort or environmental impact |
| [SEF9](../curriculum/SEF/SEF9.md), O1–O5, AS9/AS11 | Stakeholder needs, acceptance, work decomposition, dependencies, decision records, supersession | No explicit comparison of delivery processes or initial-versus-observed effort and revised forecast |
| SEF9 O17/O19/O24, AS8/AS12 | Responsible authority, data lifecycle, software lifecycle, actual configuration and restoration | No explicit organizational responsibility/handoff comparison or measured resource indicator connected to a qualified cost/environmental decision |
| [SEF10](../curriculum/SEF/SEF10.md), O5/O9/O10, AS2/AS4 | Controlled technical measurement, prerequisite transfer and release/hold | Retain; elapsed time, memory and algorithmic cost alone cannot establish electrical energy or emissions |

The [Design Guide](../curriculum/DESIGN-GUIDE.md) requires observable competency, proportional assessment and neighboring-course review before setting counts. The established audit research uses CS2023's software engineering, social/professional and sustainability areas and SWEBOK v4's engineering management and process knowledge areas as scope comparisons, not requirements to reproduce a degree or management syllabus. This proposal is a focused source-contract correction, not evidence of observed learner failure. The new required criteria warrant public governance.

## 3. Proposed change

### 3.1 Workflow selection, estimation and organizational context

Add a distinct outcome, `SEF9-O25`:

> Compare plausible software delivery processes for a bounded feature, justify an accountable ownership and handoff arrangement, estimate work with explicit assumptions and uncertainty, then compare actual effort and changed constraints against the initial estimate and revise the remaining plan without confusing elapsed time or board status with verified completion.

Prepare this in existing Module 2 with three distinct instructional objectives: compare staged and incremental delivery under change, risk and feedback constraints; decompose work and estimate effort in ranges, distinguish active effort from waiting and rework, record observations and reforecast; compare responsibilities and decision authority across requester, implementer, reviewer and support roles, including small-team/independent-study alternatives and escalation when authority is unavailable.

Replace SEF9-AS9 with successor SEF9-AS13, retaining every original Work, Criteria and Evidence clause and all mappings; add O25. Extend the existing issue-board and acceptance artifact rather than introducing another submission:

- Compare at least two credible process approaches for the same feature (for example staged verification versus incremental short feedback cycles), using uncertainty, dependency order, review access and risk to justify a choice. Neither a branded methodology nor ritual compliance is a criterion.
- Before implementation, record a small estimate range for existing meaningful work items, assumptions, uncertainty, known dependencies and responsible roles. Distinguish the person doing work from the person authorized to accept or release it; identify a handoff and escalation/stop condition when no actual authority is available. Synthetic organizational scenarios are explicitly labeled; no invented colleagues, signatures or organizational approvals.
- During the same feature delivery record actual focused effort for the estimated work, separately identify waiting or rework where relevant, retain the original estimate, explain a material difference or why the estimate held, and revise the forecast for remaining work or a bounded subsequent task. An accurate estimate need not be intentionally made wrong; no hours target or productivity ranking. Reuse the AS12 retrospective and actual review trail, without altering AS12's substantive criteria.
- Require that choices follow the evidence and that the learner can explain uncertainty, changed constraints and limits of the estimate. A board movement or claimed effort is not verified product behavior. Preserve the versioned initial/final estimates, actual effort record, process comparison, ownership/handoff decision and updated plan in the existing evidence bundle.

The initial estimate must exist before implementation. The final estimate comparison may be completed during the existing integrated delivery and reviewed at the existing final review, without treating a proposed future AS12 artifact as completed prerequisite evidence.

### 3.2 Resource-cost and sustainability reasoning

Add a distinct outcome, `SEF9-O26`:

> Evaluate a bounded software decision using an independently checked resource indicator, a transparent cost or resource-use model with units and assumptions, and a justified mitigation or trade-off; distinguish measured software behavior from modeled economic, energy and environmental consequences and state the evidence required for stronger claims.

Add one focused lesson in existing Module 3 after evidence and competing pressures: distinguish observed resource use, modeled financial cost, electrical energy and emissions; compare alternatives using common workload and correctness, state measurement boundary and limitations, and justify a proportionate resource decision.

Replace SEF9-AS8 with successor SEF9-AS14, preserving all prior Work, Criteria and Evidence and mappings; add O26. Reuse the existing professional-risk and feature decision:

- Select one material resource question for the same utility, such as retained output size, repeated processing, or unnecessary data retention. Compare two bounded alternatives under an explicitly equivalent useful workload and verified required behavior. Execute a safe local comparison with synthetic data, recording units, inputs, actual observed indicator (for example bytes written or retained, measured elapsed time with conditions, or counts of operations with a stated counting method), independent expected behavior and relevant limits. Do not weaken correctness, privacy, accessibility or recovery to obtain a favorable number.
- Construct a transparent bounded resource or cost model using the measured indicator, stated workload and conversion assumptions. For example, observed retained bytes multiplied by a modeled number of equivalent records or runs; monetary estimates use a clearly labeled illustrative unit rate or a versioned attributable rate. Avoid treating operation count, file size or elapsed time as electrical energy or carbon emissions. Energy claims require appropriate power/time or measured energy evidence and system boundaries; emissions additionally require an attributable carbon-intensity factor and its boundary/time assumptions. Such instrumentation or claims are not mandatory.
- Compare uncertainty and potential consequences, including performance, accessibility, data minimization, maintainability or user value as relevant. Choose retain, change, investigate or hold with a reason and a next verification. Record evidence, assumptions, arithmetic, decision and limitations within the existing risk analysis, and defend it without relying on an AI-generated conclusion. Review the same artifact with the existing independent reader; no additional reviewer or external environmental certification.

### 3.3 Existing scope and sequencing

Retain SEF5 and SEF10 unchanged. SEF5 supplies quality preparation; SEF10 verifies actual prior evidence at entry and applies relevant professional reasoning to one utility. Do not require repeat estimation or resource investigations in SEF10 solely to duplicate SEF9 credit. APP and other specialist programs retain their deeper cost, capacity and organizational/system responsibilities. No enterprise-management or sustainability-specialist claim follows from this common literacy.

## 4. Alternatives considered

| Alternative | Decision and rationale |
| --- | --- |
| Separate management or sustainability course | Reject; bounded common competence belongs in the existing professional feature |
| Require Scrum ceremonies or a commercial tracker | Reject; evidence-driven process selection is more transferable and accessible |
| Grade exact estimates or reward fastest completion | Reject; evidence of revising uncertainty matters, not conformity to an arbitrary productivity target |
| Require live cloud billing, power meter or carbon dashboard | Reject; a local actual indicator and qualified model establish the intended bounded reasoning |
| Add capstone assessments | Reject; prerequisite evidence and existing capstone defense already establish transfer |
| Strengthen SEF9 planning and professional-risk assessments | Preferred; independently testable criteria with existing artifacts and no new summative count |

## 5. Impact assessment

SEF9 retains nine modules and eight required assessments, with 24 predecessor outcomes retained and two new outcomes (26 total). Proposed lessons: three in Module 2 and one in Module 3 (85 to 89), subject to instructional coherence review. These are consequences of distinct learning objectives, not numerical targets. No prerequisite, course identity, course format, governance or license change. Update the SEF catalog and its source counts (currently 160 outcomes, 68 assessments; proposed 162 and 68 subject to recount). Draft status remains unchanged. Consumers must not claim historical assessment completion establishes the new criteria; no release or repin is authorized.

Provisional incremental learner effort: 4–7 hours of focused preparation/practice and 2–3 hours of evidence/analysis, including estimate reconciliation during the existing delivery; 30–60 minutes incremental reviewer effort. These are planning estimates, not measured workload or proof that current pacing accommodates the change. The learner effort recorded in a task is also not representative course-duration evidence without an appropriate trial.

## 6. Compatibility and transition

Use successors AS9 → AS13 and AS8 → AS14. Preserve all existing outcome descriptions and prior substantive criteria, including RFC 0009 threat modeling and RFC 0012 lifecycle/configuration obligations. Reconcile all current reuse references (including AS12 references and the current AS8 artifact references where applicable), module mappings, completion text, catalog and affected regression suites. Preserve historical identifiers and revision-specific decisions rather than rewriting historical evidence or silently imposing new criteria on completed records. No compatibility reader, new assessment, forced tooling or consumer pin change.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Process becomes ceremony or management theory | Compare decisions against actual feature constraints and existing artifacts |
| Learner time is surveilled or graded by speed | Minimal learner-owned effort record, ranges and honest uncertainty; no monitoring or speed quota |
| Simulated organization is represented as real | Label synthetic roles; record genuine reviewer response and actual authority limits |
| Resource proxy is misrepresented as carbon or energy | Explicit units, system boundary and conversion assumptions; disallow unsupported impact claims |
| New obligations overload delivery | Reuse actual feature/retrospective and risk review; calibrate effort before readiness |
| Existing security and lifecycle obligations are weakened | Exact predecessor comparison and positive/negative mapping checks |

## 8. Validation plan

Review the precise source changes against the pinned predecessor and verify every predecessor outcome, assessment field and current/historical reference. Verify O25 preparation and evidence for both initial and revised plan, O26 preparation and an actual comparable local resource indicator plus qualified model. Recount modules, lessons, outcomes and assessments from source. Add regression checks for successor mappings, retained predecessor clauses and negative cases (e.g. missing estimate revision or unsupported proxy-to-energy claim in the required contract). Run the full current-curriculum, SEF integrity, inventory, documentation, links, DCO and applicable Toolkit/consumer checks on the actual implementation revision.

Before readiness, run a disposable synthetic-feature resource comparison with independent expected output and actual indicator, review a complete sample initial/observed/revised effort trail, obtain independent academic review and measure learner/reviewer workload. A disposable Python standard-library probe compared two CSV line-ending representations with quoted synthetic rows, including embedded newline, comma and quote cases. Both decoded to the independently specified four rows; observed sizes were 69 and 65 bytes. For 100 equivalent retained copies the simple model gives 6,900 and 6,500 bytes, excluding filesystem overhead and other workload effects. This proves bounded mechanism feasibility only, not environmental benefit or a mandated format choice. No actual learner trial, observed effort trajectory, energy measurement, full assessment or hosted implementation validation is claimed.

## 9. Open questions

Whether the added preparation and evidence fit the existing workload; which resource comparison best fits the selected learner feature without artificial functionality; how reviewer access and estimate evidence can be accommodated in independent study. Resolve these through review and actual trial evidence, not scope expansion.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/310#issuecomment-7317046596)
- **Rationale:** Explicit common professional reasoning in existing SEF9 artifacts with no added summative count, preserved predecessor obligations and truthful resource claim boundaries.
- **Conditions:** Separate accepted public decision and reviewed implementation, exact preservation and validation; independent academic review and actual learner/reviewer workload remain separate.
- **Implementation pull request:** pending
