# RFC 0018 — Common human-centered engineering literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Make a bounded user-task and access-barrier evaluation an observable shared foundation in SEF9, then require relevant transfer in the existing SEF10 utility release decision. Use the same CSV feature, stakeholder brief, independent reader and learner-owned capstone already required. No specialist HCI course, new assessment submission, participant recruitment, hosted service or graphical application is necessary.

## 2. Problem

The reviewed public baseline is [6975558848a282c2a6f860ef5b5eec9a9f3f5e91](https://github.com/0xbuffdev/open-engineering-education/commit/6975558848a282c2a6f860ef5b5eec9a9f3f5e91). The existing contracts are substantial:

- [SEF9](../curriculum/SEF/SEF9.md) O1 and AS13 identify two user contexts, needs, unknowns and observable feature acceptance; O20 and AS14 require navigable text, CLI help/error explanations, non-color-only status, an independent reader response and a corrected handoff. Module 6 already teaches accessible communication. These contracts do not explicitly require comparing a concrete access barrier and a mitigation against the same representative task, with actual task/recovery evidence separated from inferred usability.
- [SEF10](../curriculum/SEF/SEF10.md) O1, AS1, O10 and AS4 require a useful scoped utility, independently inspectable behavior, accessible handoff and responsible release/hold. Module 5 covers meaningful error/status and navigable documents. AS4 does not explicitly require task-level transfer of a barrier comparison and mitigation. A technically successful test or a reader's challenge is not automatically observed usability among intended users.
- [APP17](../curriculum/APP/APP17.md), [APP2](../curriculum/APP/APP2.md) and [APP9](../curriculum/APP/APP9.md) remain the specialist application route for semantic interfaces, interaction and product evaluation. Common literacy should prepare learners for that progression, not repeat it.

The [ACM/IEEE-CS/AAAI CS2023 report, Human-Computer Interaction knowledge area](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm) treats user-centered design and evaluation, accessibility and inclusive design as related but distinct knowledge. [W3C WCAG2ICT, December 2025 Group Note](https://www.w3.org/TR/2025/NOTE-wcag2ict-22-20251211/) provides informative guidance on non-web software and documents, including text error identification; applicability requires judgment and is not certification. The [GOV.UK moderated usability-testing guidance](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) distinguishes realistic tasks and observation with actual participants from assumptions. These support a bounded task-based competency, not importing all of HCI into SEF or pretending a synthetic walkthrough is user research.

## 3. Proposed change

### SEF9 — first substantial common owner

Retain every existing outcome and required assessment obligation, including authentic independent review, non-AI professional judgment, privacy, licensing, resource reasoning and safety. Add:

- **SEF9-O29:** Evaluate a representative software task against an explicitly described user context and access barrier, compare a feasible mitigation with the original behavior using independently checkable task and recovery evidence, and justify a bounded revision or hold decision while distinguishing observed behavior, participant evidence, assumptions and unresolved usability limitations.

Add one focused Module 6 lesson after the existing CLI help/error lesson: **Task-based evaluation under access constraints** — select a representative task and observable completion/recovery conditions; compare the current behavior and one feasible alternative under an explicit device, language, connectivity or other access constraint; distinguish a synthetic walkthrough, actual observed interaction, automated behavior check and representative user evidence. Retain the current lessons and sequence the new lesson before the related summative evaluation. Use the existing stakeholder stories from AS13; no change to AS13.

Replace AS14 with **SEF9-AS17**, retaining all predecessor outcomes, Work, Criteria and Evidence verbatim except successor references and these additions. Map O29 in Module 6 and AS17.

- **Work addition:** On the same CSV feature, select one meaningful task from the existing brief and state the intended audience, contrasting context, evidence provenance, initial uncertainty, observable completion and safe recovery. Compare baseline and a feasible mitigation (for example, a clear non-color error and next-step command for an invalid destination with existing output preserved, plus locally available help under limited connectivity). Execute or replay the relevant task and failure/recovery cases in a safe synthetic environment; record the command, expected behavior, actual output/status and protected-state evidence. Check the navigability of help and handoff without images or color dependence. Reuse the required independent reader to challenge a task assumption or mitigation and document a bounded improvement or justified hold. Label supplied/synthetic scenarios and participant-free walkthroughs; if actual user observation is undertaken, record consent, minimized evidence and limitations. Do not recruit participants as a prerequisite or invent interviews or approvals.
- **Criteria addition:** The task and barrier are concrete and relevant to the user context; the mitigation comparison uses the same meaningful task, falsifiable success and failure/recovery conditions and independently derived expectations. The learner demonstrates actual inspectable behavior and evidence rather than only a design claim; meaningful text error/status, navigation and safe recovery are evaluated. The revision or hold decision follows evidence and actual reviewer challenge. A reviewer is not presumed representative of intended users, a synthetic scenario is not an observed participant study, and passing a local check is not proof of universal accessibility, usability or legal compliance.
- **Evidence addition:** A concise task/context/barrier comparison within the existing risk and review artifacts; baseline and mitigation expected/observed outputs or reproducible commands, error/status/help and recovery evidence, actual independent reader feedback and revision/hold rationale, provenance and untested constraints. Existing tests and handoff may be reused when they support the claims.

### SEF10 — transfer, not another research project

Retain O1–O10 unchanged; O1 and O10 already express user problem and accessible responsible-release capabilities. Replace AS4 with **SEF10-AS5**, retaining every prior outcome mapping and criterion. Add one focused Module 5 lesson after the existing accessible interfaces lesson: **Verify a representative task under a constraint** — apply earlier task/barrier reasoning to the utility, reusing the actual error and recovery evidence, documenting a feasible mitigation and its limitations. The existing Module 1 brief and scope remain unchanged.

- **Work addition:** Select one meaningful task of the same capstone utility and an explicitly relevant contrasting access context. Reuse the brief, CLI help and failure cases, clean-start replay and existing review/risk records to compare the baseline and feasible mitigation with independently specified success and safe recovery conditions. Record actual local behavior, a meaningful error/status and navigable instructions, the resulting revision or qualified hold and the limitations of the evidence. A supplied/synthetic scenario is acceptable; do not present the existing defense-policy self-review route as independent user research. Preserve every earlier review and graduation requirement and the existing permitted review routes.
- **Criteria addition:** The transfer is relevant to the actual utility and supported by inspectable expected/observed behavior, task outcome, barrier/mitigation comparison, recovery and justified decision. Distinguish actual independent reviewer or participant observation from labeled self-replay and hypothetical user assumptions. Do not claim complete accessibility compliance or generalizable usability from this evidence. A material safety, rights, privacy or existing graduation failure remains blocking.
- **Evidence addition:** Link the existing versioned task/acceptance and release evidence to the baseline/mitigation comparison, actual outputs, recovery and limitations and actual review or explicitly labeled replay under the current defense policy. No second project or separate participant study.

The common level does not require visual interaction design, comprehensive accessibility auditing, cognitive models, comparative interface prototypes or full localization. Preserve those as role-specific depth in the application curriculum where appropriate. No change to global requirements, conformance or prerequisite graph.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain current stories and accessible handoff only | No extra work | Does not require an explicit task/barrier/mitigation evaluation | Reject for the bounded gap |
| Standalone HCI course or new project | More breadth | Duplicates professional and specialist application work; introduces unrelated assessment load | Reject |
| Require real participant studies in both courses | Could produce richer evidence | Recruitment, consent, access and representativeness are not guaranteed; repeats the specialist route | Reject as a universal requirement |
| Integrate one bounded evaluation and capstone transfer | Observable common competency with existing artifacts | Adds some preparation and evidence-review time | Prefer |

## 5. Impact assessment

SEF9 would publish 29 outcomes rather than 28, 94 lessons rather than 93, nine modules and eight required assessments. SEF10 retains ten outcomes, six modules and four required assessments, adding one focused application lesson. SEF totals would become 167 outcomes and retain 68 required assessments across eleven courses; all 76 OEE course identities and the prerequisite graph remain unchanged. These counts describe the candidate, not fixed design targets.

SEF9 already records unmeasured incremental estimates of 26–43 focused learner hours across RFCs 0009, 0012, 0013, 0014 and 0017, excluding separate reviewer time. Estimate 1–2 hours of focused preparation/practice and 1–2 hours of integrated evidence for this proposal, plus 15–30 minutes of additional reviewer effort. SEF10 estimate 1–2 focused hours using existing task and release artifacts. These are provisional estimates, not observed time. Do not presume the existing 10–12 and 10–14 week allocations are adequate. Review congestion and pacing before implementation; defer or improve instructional decomposition if the bounded activity cannot be supported proportionately. Retain all required independent feedback and accessible equivalent routes. No paid product or new service, participant recruitment, specialist interface implementation or personal data is required.

The courses remain draft. Versioned consumers must represent successor assessment IDs and O29 without retroactively reinterpreting prior completion. No global specification, conformance, licensing, governance, accreditation or readiness change. No release or repin is authorized.

## 6. Compatibility and transition

Preserve the exact 28 SEF9 and ten SEF10 predecessor outcome descriptions and every predecessor assessment obligation. Add O29 and successor AS17 for AS14, and successor AS5 for SEF10-AS4. Reconcile active assessment crosswalks, rubric, completion and milestone references, catalog and current regression checks; retain revision-scoped historical IDs and immutable release fixtures. Prior completion records remain linked to the assessed revision; new evidence is necessary to claim the added competency under a later contract. A merged RFC decision does not itself amend the course.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Confusing functional tests or reviewer feedback with actual representative usability research | Explicit provenance, task observation boundaries and qualified claims |
| Repeating the SEF9 investigation in the capstone | Apply it to the actual different utility and reuse its existing release evidence |
| Adding artificial inaccessible exercises or recruitment | Local synthetic task, text-first help, consent only if actual participants are involved |
| Overloading professional assessments | Reuse existing tasks, review and tests; inspect cumulative workload and measure learner/reviewer effort |
| Treating a local check as formal accessibility certification | Record untested assistive workflows, platforms and applicability limitations |

## 8. Validation plan

Before implementation, recheck the cumulative workload and instructional progression in affected modules. Verify that O29 is taught before AS17 and assessed, every predecessor obligation remains intact, SEF10 transfer follows verified SEF9 preparation, and all successor references and catalog counts agree. Compare existing and candidate source blocks explicitly. Test negative omissions of task/context/barrier, actual baseline/mitigation evidence, recovery, provenance and reviewer/decision limitations. Include a synthetic task example in which an invalid output destination returns a meaningful error without overwriting a valid export, followed by a corrected invocation; distinguish an executed test from an observation with real users. Check navigation and non-color-only text directly; do not claim an assistive-technology trial without actually executing one. Run applicable curriculum, inventory, Markdown, link, public-boundary, DCO and Toolkit/consumer checks. No local learner trial, representative participant observation, independent academic review or actual workload measurement is asserted here.

## 9. Open questions

Can learners distinguish functional, reviewer and participant evidence without specialist research preparation? Can learners and independent reviewers complete the cumulative professional work within reasonable pacing? Which real access constraints require further specialist study? Resolve through targeted learner/reviewer evidence; do not infer readiness or universal accessibility from source inspection.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/321#issuecomment-7321405101)
- **Rationale:** Existing requirements and accessible handoff do not explicitly assess task-level barrier/mitigation and recovery reasoning; integrate one bounded evaluation and relevant capstone transfer without specialist duplication.
- **Conditions:** separate reviewed implementation after recorded acceptance; independent review and measured learner feasibility remain outstanding
- **Implementation pull request:** [#322](https://github.com/0xbuffdev/open-engineering-education/pull/322) merged; [#323](https://github.com/0xbuffdev/open-engineering-education/pull/323) corrected older regression assertions
