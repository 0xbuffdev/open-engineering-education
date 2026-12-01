# RFC 0014 — Common AI literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #273](https://github.com/0xbuffdev/open-engineering-education/issues/273) (related scope; not approval or closure)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Establish common AI literacy for all engineering pathways within SEF9, beyond correct use of a coding assistant. Compare explicitly specified programs, classical AI, learned predictors and generative systems through bounded supplied cases, actual independently checked observations and accountable decisions. Retain SEF8 mathematical preparation and AI Engineering specialist depth. No model training, paid assistant, additional project, course, module or assessment count.

## 2. Problem

At [reviewed source 587fb0c1110e](https://github.com/0xbuffdev/open-engineering-education/tree/587fb0c1110e351fe80b8afb9152dc331648c8e8), the existing curriculum contains the following:

| Owner | Established evidence | Remaining boundary |
| --- | --- | --- |
| [SEF8](../curriculum/SEF/SEF8.md), O8–O10, O14, O16 and AS4/AS6/AS7 | Probability, statistical inference, uncertainty and bounded optimization | Mathematical competence is complementary; it does not itself establish distinctions between AI mechanisms or justified deployment decisions |
| [SEF9](../curriculum/SEF/SEF9.md), O8–O13 and AS4/AS5/AS6 | Context-conditioned proposals, authentic assistant evidence, scoped permissions, independent tests, repair and instruction authority | Coding-assistant verification does not explicitly require comparison with rule-based or learned prediction systems, data dependence and generalization limits |
| SEF9 O17/O19/O21/O26, AS14/AS13 | Professional harm, privacy, threat modeling and resource reasoning | Retain these existing duties; do not duplicate them as an AI ethics assessment |
| [AI3](../curriculum/AI/AI3.md), O1–O17; [AI4](../curriculum/AI/AI4.md), O1–O6; [AI9](../curriculum/AI/AI9.md), O1–O7 | Classical reasoning/search, fitting and evaluation, generative modeling and transformer implementation | Specialist implementation remains outside the shared foundation |

The [Design Guide](../curriculum/DESIGN-GUIDE.md) requires observable outcomes and proportional assessment. The existing disciplinary scope comparison draws on [CS2023](https://csed.acm.org/) AI introduction and societal/professional considerations; this proposal establishes bounded explanation and evaluation, not specialist AI credit or a claim of academic equivalence. A concrete gap in the required source evidence is identified, not an observed learner failure.

SEF9 has only SEF5 as a formal prerequisite. SEF8 can be studied on a different branch of the SEF sequence, so a SEF9 assessment must not assume its completion or require statistical derivations, matrix algebra or optimization.

## 3. Proposed change

### 3.1 Common capability and preparation

Add a distinct outcome, `SEF9-O27`:

> Distinguish explicitly specified software behavior, classical AI reasoning, learned prediction and generative systems using their mechanism, data dependence, outputs and limits; interpret a bounded independently checked comparison, identify generalization and unsupported-output risks, and justify when to use, verify, constrain or decline AI with accountable human oversight.

Add three focused lessons at the beginning of existing Module 7, before assistant-specific context, permissions and provenance:

1. **Mechanisms and task boundaries.** Compare handwritten rules, classical search or knowledge-based reasoning, a supplied learned predictor and a generative system. Distinguish programmed rules from parameters fitted using examples; explain training versus inference, classification/prediction versus generation, and output variability. These categories overlap: classical AI may be deterministic, a fitted model may have deterministic inference, and generative systems may also be learned. Neither variability nor human-like output establishes a model's mechanism or correctness. Explain the mechanism using supplied documentation rather than guessing from outputs.
2. **Examples, generalization and independent expectations.** Inspect the documented provenance of a tiny supplied predictor, its data assumptions, and a separate evaluation case table; compare expected labels and actual behavior with a rule baseline on a familiar and changed scenario. Explain a concrete mismatch, representativeness and data or distribution change without formal statistical estimation, training, or implying generalization from a few cases.
3. **Generated output, limits and justified use.** Inspect an authentic attributable recorded assistant proposal or accessible live response using independently known feature facts/tests; identify unsupported claims or actions and distinguish generation from execution and verification. Compare when a simple rule, learned decision aid, generated suggestion or no AI is appropriate, including uncertainty, human review, access/privacy, failure impact and a stop or fallback decision.

Retain the existing nine Module 7 lessons and the Module 8 verification/repair progression. The new lessons establish concepts before assistant-specific application. Use existing Module 7 and 8 preparation and the same synthetic CSV feature; no separate required course or new technology prerequisite.

### 3.2 Assessed evidence

Replace `SEF9-AS4` with successor `SEF9-AS15`. Retain every original Work, Criteria and Evidence clause and all outcome mappings; add O27. Extend the existing proposal and independent explanation with the following requirements:

- Use one compact synthetic decision case linked to the existing feature (for example whether a task record requires human review). Compare a small explicit rule and a supplied, inspectable, already-fitted predictor with documentation of its mechanism, parameters or example-based decision rule, fitting provenance and input/output limits. A standard-library executable fixture or equivalent transparent table-based evaluation is sufficient; a manually applied documented model must be labeled manual evaluation, not runtime inference. Do not call a handwritten threshold a trained model unless its fitting provenance is actually supplied.
- Independently specify expected outcomes from the task policy, not the predictor's own outputs; compare rule and predictor behavior on the same supplied evaluation cases, including a normal case and a changed/atypical case revealing a limitation or disagreement. Record actual observed outputs from the executed or explicitly manually evaluated mechanisms; identify a documented data assumption and explain why the small comparison cannot prove broader performance, fairness or calibration. An artificial disagreement alone is not proof of distribution shift or bias.
- Contrast these with a documented classical AI example (e.g. goal/constraint search) and the same authentic assistant proposal already required by AS4. Identify the actual type of output, supported mechanism evidence and unknowns, the difference between a generated suggestion and verified execution, and one independently checked supported or unsupported claim. If the proposal has no unsupported claim, explain a concrete independent check and its limitation; retain all existing required defect work in AS5 separately.
- Produce a compact comparison within the existing AI plan, evidence and decision log: task fit, mechanism, data dependence, assumptions, independently expected/observed result, limitations, use/no-use choice, fallback or escalation condition, and human decision owner. Explain the reasoning without querying the assistant during the existing independent explanation. No new report, mandatory training, API account, live model call, hosted service, hardware accelerator or duplicate AI defect audit.

Criteria require that mechanism claims follow documentation and evidence rather than output appearance; prediction and generation are not falsely treated as exclusive of learning; test cases have independent expected behavior; limitations and data dependence are correctly qualified; the selected approach is proportionate to the task and a human retains responsibility for approval. Retain the original permission, attribution, real verification and unassisted explanation requirements. A synthetic case or supplied prefit model does not establish training competence, production reliability, general model quality or real user impact.

Evidence is integrated into the current AS4 plan and accepted/modified/rejected decision log: source and rights/provenance for supplied cases, documented predictor and explicit rule, independent expected and actual outputs, authentic assistant proposal pointer and verification, comparison and qualified decision/fallback, and existing reviewer evidence. Materials must be lawful to redistribute or supplied under a permitted access arrangement, accessible in text and usable without a paid provider. Unknown model training details stay unknown; use an inspectable toy predictor when commercial documentation is insufficient.

### 3.3 Ownership and boundaries

Retain SEF8 unchanged and do not add SEF8 to SEF9 prerequisites. SEF8 supplies mathematical and numerical depth independently; SEF9 owns the common explanation and evidence boundary. AI3 owns actual classical reasoning implementation; AI4 owns fitting, statistical evaluation and generalization; AI9 owns generative-model mechanisms, training/inference and specialist evaluation. Do not import those course assessments into SEF. SEF10 verifies genuine SEF9 prerequisite completion and its existing relevant transfer/defense, not a new AI project or repeat AI literacy exam.

## 4. Alternatives considered

| Alternative | Decision and rationale |
| --- | --- |
| Leave AI literacy implicit in assistant use | Reject; responsible tool use alone does not demonstrate mechanism distinctions or data dependence |
| Assign the requirement solely to SEF8 | Reject; numerical competence and general AI literacy are distinct, and SEF8 is not a SEF9 prerequisite |
| Create a new AI foundations course or mandatory training exercise | Reject; specialist mechanisms already have owners, and bounded common reasoning does not require training |
| Require a particular live or paid model | Reject; authentic recorded evidence and accessible local/supplied cases suffice |
| Extend the existing SEF9 proposal assessment | Preferred; preserve actual verification while assessing distinct common literacy |

## 5. Impact assessment

SEF9 retains nine modules and eight required assessments; 26 predecessor outcomes remain unchanged and O27 is new (27 total). Three focused lessons in Module 7 would move the current lesson count from 89 to 92; the count follows the distinct objectives, not a quota. The SEF catalog would contain 163 outcomes and 68 assessments, subject to actual recount. Update the stale overview count and current professional-assessment reference left after RFC 0013 (the overview still describes twenty-four outcomes and AS8). No change to SEF8, SEF10, the AI program, formal prerequisites, specification format, licensing or governance.

Provisional incremental learner effort: 3–5 hours of preparation/practice and 1–2 hours for evidence and explanation, with 20–40 minutes additional reviewer effort within the existing proposal review. These estimates are not observed workload and do not establish that existing pacing is sufficient. All courses retain draft status and historical completion remains tied to its assessed revision. No release, consumer repin or conformance/readiness claim.

## 6. Compatibility and transition

Record AS4 → AS15, retaining all predecessor outcome descriptions, work, criteria, evidence and existing independent review. Update current AS4 references, including the AS14 reuse range (explicit AS15 and AS5–AS6), mappings, overview, completion clause and catalog. Preserve historical AS4 identifiers and prior RFC obligations, including RFC 0009, RFC 0012 and RFC 0013. Update affected existing regressions and add exact predecessor, mapping and negative evidence checks. No compatibility reader or separate portfolio.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Oversimplified deterministic versus AI dichotomy | Compare mechanism and documented fitting provenance; explicitly teach overlap |
| Toy or synthetic outputs treated as actual training or broad model evaluation | Distinguish supplied, executed and manually evaluated evidence; disclose scope and unknowns |
| Hidden SEF8 or specialist mathematics prerequisite | Use bounded rules, documented prefit cases, simple comparisons and existing SEF9 programming preparation |
| Paid access or unverifiable model provenance | Reuse authentic recorded assistant evidence and lawful accessible local predictor cases |
| Duplicated safety, ethics or capstone evidence | Reuse existing artifacts and preserve independent specialist boundaries |
| Cumulative workload | Measure actual incremental learner/reviewer effort before readiness |

## 8. Validation plan

Compare exact predecessor source and all eight assessment blocks; preserve original obligations and verify current versus historical references. Check module preparation before assistant-specific work, independent expected/observed results, O27 mapping and explicit nonclaims. Run a disposable bounded comparison of a documented prefit predictor and a rule on fixed synthetic cases, independently checking expected labels and noting disagreement. Review one attributable assistant record and actual verification in the existing assessment; do not represent a fabricated transcript as authentic. Add negative tests for missing O27 mapping and weakened required evidence. Recount the catalog and run current-curriculum, SEF integrity, inventory, Markdown, link, DCO and applicable Toolkit/consumer validation on the actual implementation revision.

A disposable Python standard-library feasibility probe fitted a one-dimensional nearest-centroid toy predictor using synthetic labeled pairs (1,0), (3,0), (7,1), (9,1), producing centroids 2 and 8. The fitting was solely to document the supplied fixture, not a learner requirement. An independent review policy labels a record for review at score 6 or above or with a critical flag. Separate cases (score, critical flag) (2,false), (8,false), (2,true), (5,false) have expected labels 0,1,1,0; the actual rule produced 0,1,1,0 and the supplied predictor produced 0,1,0,0. The predictor omits the critical flag, so a known policy-relevant case fails; that is not evidence of population-level accuracy, bias or distribution shift. No authentic assistant-record review, learner trial, measured workload or independent academic approval is claimed. Require actual learner and reviewer evidence before readiness decisions. No broader AI specialization or scope adoption.

## 9. Open questions

Which lawful, accessible prefit fixture best suits the existing feature scenario without introducing artificial functionality? Does the incremental effort fit existing pacing? Can independent learners obtain authentic recorded proposals and qualified review without additional cost? Resolve these through actual evidence, not assumed access or expanded course scope.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/312#issuecomment-7317361036)
- **Rationale:** Distinct common AI literacy is assessed through existing evidence, preserving prerequisites, specialist depth and predecessor obligations.
- **Conditions:** Separate public acceptance and reviewed implementation; exact predecessor preservation, applicable validation, independent review and actual learner/reviewer workload remain separate.
- **Implementation pull request:** pending
