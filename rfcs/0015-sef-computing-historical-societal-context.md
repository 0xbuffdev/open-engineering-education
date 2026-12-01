# RFC 0015 — Computing history and societal context in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #273](https://github.com/0xbuffdev/open-engineering-education/issues/273) (related scope, not approval or closure)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Make historical and societal contextual reasoning an observable common foundation competency in SEF1. Extend its existing program-to-output investigation with a short, sourced comparison of a historical computing development and its use context. Preserve all technical evidence, beginner entry, and later SEF9/SEF10 responsibilities. No separate history course, chronology exam, additional project or assessment count.

## 2. Problem

At [reviewed source 71ae3933836c](https://github.com/0xbuffdev/open-engineering-education/tree/71ae3933836cb5838618699a82436fbe65d3e9d0):

| Owner | Current evidence | Remaining boundary |
| --- | --- | --- |
| [SEF1](../curriculum/SEF/SEF1.md), Module 1 lesson 1, optional formative history practice, O5–O7 and AS3 | Historical introduction, reference-machine limits, actual instruction/device traces and software/firmware/OS boundaries | No required source-backed historical comparison or societal context evidence; optional narrative cannot establish summative mastery |
| [SEF9](../curriculum/SEF/SEF9.md), O17/O19/O20 and AS14 | Ethics, foreseeable harm, privacy, accessible communication, real reviewer feedback and accountable decisions | Retain applied professional evidence rather than repeat a history task |
| [SEF10](../curriculum/SEF/SEF10.md), O9/O10 and AS4 | Genuine prerequisite mastery, relevant conceptual transfer, project-specific release/hold judgment and unassisted defense | Retain verification and relevant transfer; do not force unrelated historical features into a CLI project |

The [Design Guide](../curriculum/DESIGN-GUIDE.md) derives course requirements from capabilities, not target counts. [CS2023](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm) treats societal, ethical and professional context as integral to computing education. Its [SEP development material](https://csed.acm.org/knowledge-areas-society-ethics-and-professionalism-sep-sigcse-2022-version/) gives examples of historical developments and contextual reasoning (an earlier draft, not a binding current standard). This supports introductory contextual literacy, not a claim of academic equivalence or proof of learner failure.

## 3. Proposed change

### 3.1 Foundational outcome and instruction

Add `SEF1-O8`:

> Explain and compare a bounded historical development in computing using attributable evidence, relate a changed technical capability and an enduring principle to the course machine model, and analyze a plausible societal benefit, access constraint or adverse consequence for identified users or institutions while distinguishing documented fact from inference.

Retain all seven existing outcomes. Preserve the existing Module 1 introductory overview, which gives orientation before detailed mechanisms are taught. Add one focused lesson after Module 8's **Model Boundaries** lesson:

- **Computing developments in historical and societal context** — Compare two documented computing systems or use contexts across a bounded historical transition; locate the change in an actual technical capability, explain an enduring principle through the already understood reference-machine trace, examine who could use the systems and what a benefit or access constraint meant in that setting, distinguish evidence from inference and qualify unsupported claims. No date memorization, programming or specialized historical research prerequisite.

Module 8 is the appropriate place for assessment preparation: learners already understand gates, stored state, instruction execution and I/O. Preserve Module 1's introductory orientation; do not create a duplicate timeline lesson there.

### 3.2 Required evidence within the existing investigation

Replace `SEF1-AS3` with successor `SEF1-AS4` (program-to-output and contextual investigation). Keep the complete existing Work, Criteria, Evidence and O5–O7 mappings, including the actual normal and fault reproduction by a reviewer. Add O8 and the following requirements.

**Work:** Select one bounded transition related to an existing diagram, trace or model limitation (for example, earlier institutional computers versus a documented microprocessor-based personal computer, or a transition from discrete switching components to integrated circuitry in a documented application). Use at least two attributable credible source items that together support the technical and use-context claims, including at least one primary historical artifact, reputable museum/archives account or scholarly source. Prefer independently originating accounts when corroborating the same disputed or material claim. Identify the two compared contexts, approximate period, one specific change in capability or access, one enduring technical principle illustrated by the learner's actual reference-machine diagram or trace, and at least one plausible benefit, constraint or harm for identified people or institutions. Explain one relevant limitation or unanswered question. Link the comparison to the existing model-boundary explanation instead of producing another project or separate history essay. A concise accessible comparison table or equivalent structured prose is sufficient.

**Criteria:** Historical and technical claims follow the cited evidence; the comparison identifies an actual technical change, an enduring principle, the simplified model's boundary, and a specific affected group/context. Distinguish observed or documented historical facts, source interpretation and the learner's reasoned inference. Do not claim that a single invention automatically caused adoption, equal access or a particular societal outcome. Correct attribution and substantive reasoning matter, not a fixed chronology, word count, exact choice of technology or unsupported modern-day analogy. A reviewer can inspect the cited evidence and challenge one contextual claim within the existing defense. Preserve all previous circuit, trace, fault and reviewer requirements.

**Evidence:** Extend the existing diagram/model-limit evidence with the compact comparison, attributable source titles/locators, relevant claim-to-source pointers, reference-machine evidence pointer, explicitly qualified impact/constraint and remaining uncertainty, and reviewer feedback or clarification. Where a source is instructor supplied offline, record provenance, source date if known, permission/access basis and enough locating information for the reviewer. No paid material, live website access during evaluation, or new compulsory hardware.

Suitable optional starting sources:

- Computer History Museum, [The Silicon Engine timeline](https://www.computerhistory.org/siliconengine/timeline/) and [Microprocessor Integrates CPU Function onto a Single Chip](https://www.computerhistory.org/siliconengine/microprocessor-integrates-cpu-function-onto-a-single-chip/): distinguish the integrated processor from the complete system and identify the historical mechanism.
- Computer History Museum, [Personal Computers — Selling the Computer Revolution](https://www.computerhistory.org/brochures/personal-computers/): documented applications and marketing context, not proof of universal access or social causation.
- Information Processing Society of Japan, [Personal Computers](https://museum.ipsj.or.jp/en/computer/personal/): a geographically distinct collection of documented systems and milestones. Do not infer nationwide adoption or individual access from exhibit listings.

These sources were checked as publicly accessible starting points; learners may select other credible, legally accessible sources. Source citations do not grant redistribution rights. Use links, original learner summaries or legally supplied extracts; no copying proprietary museum material into the curriculum is required. Historical comparison is a reasoned exercise, not evidence that any particular learner has completed it.

### 3.3 Transfer boundaries

Retain SEF9 and SEF10 course contracts unchanged. SEF9 already assesses concrete societal harm, access barriers, rights, privacy and professional accountability on the existing feature. SEF10 already requires authentic SEF1 prerequisite evidence and relevant transfer, and independently assesses real project risk and release judgment. A capstone may refer to its earlier contextual evidence when relevant, but it must not repeat the historical investigation, require a special historical artifact or implement artificial features. The prior verified SEF1 completion remains distinct from capstone-specific evidence. Environmental resource-cost reasoning remains owned by SEF9 O26/AS14 under RFC 0013.

## 4. Alternatives

| Alternative | Decision |
| --- | --- |
| Keep history optional | Reject: the current optional activity does not demonstrate assessed contextual reasoning |
| Create a standalone computing history course | Reject: the bounded common capability fits existing machine and professional reasoning |
| Add a required history essay or test | Reject: a compact sourced comparison can extend existing model-boundary evidence |
| Make SEF9 or SEF10 repeat the historical investigation | Reject: their existing professional and transfer evidence has a different purpose |
| Extend SEF1's existing integration investigation | Preferred: maintains beginner entry, authentic technical reasoning and a separate contextual competency |

## 5. Impact assessment

SEF1 currently has seven outcomes, eight modules, 41 lessons and three required summative assessments. The proposal adds one outcome and one focused lesson in the existing integration module; three assessments remain. SEF1-AS4 succeeds SEF1-AS3 rather than silently changing the historical contract. SEF-wide outcomes increase from 163 to 164 if implemented, with 68 assessments unchanged. No course, program, module, formal prerequisite, mandatory simulator, new deliverable, graduation requirement outside the existing outcome-based contract or status promotion.

Estimate 1–2 focused hours for preparation and source comparison and 30–60 minutes for integrating the evidence and explanation, plus 15–30 minutes of reviewer effort within the existing investigation. These are unmeasured incremental estimates; preserve the five-week draft planning duration pending actual workload calibration.

## 6. Compatibility and transition

Keep the seven prior outcome descriptions and all three predecessor assessment obligations intact. Update active AS3 references in SEF1's assessment coverage table, environment, reference-machine section and assessment definition to AS4. Inspect other current source references and regressions, preserving historical identifiers in revision-scoped documents. Move the optional history narrative into the explicit assessed comparison rather than requiring two versions of the same work. Add the O8 module and assessment mapping, historical transition note and catalog count. Update tests for successor identity without weakening prior machine semantics, circuit inspection or independent reproduction.

## 7. Risks and mitigation

| Risk | Mitigation |
| --- | --- |
| Trivia or unbounded historical research | One constrained comparison integrated into the existing model explanation |
| Technological determinism or unsupported societal claims | Identify affected groups and distinguish source-backed facts, plausible inference and unknowns |
| Dependence on paid archives or live internet | Public sources or lawfully supplied accessible text with locators |
| Duplicate professional assessment | SEF9 and SEF10 retain their existing applied responsibilities |
| Burden on beginners | Place after existing technical preparation; no new language, hardware or specialist terminology requirement |
| Incorrect historical credit | Record AS3 to AS4 transition and review evidence at the assessed revision |

## 8. Validation plan

Verify exact predecessor outcome and assessment preservation, all current/historical reference reconciliations, module mappings, lesson progression and actual catalog counts. Add regression checks for O8 coverage, retained technical obligations and required contextual evidence; negative mutations must catch missing mapping and removed source/impact qualifications. Review a concise sourced sample comparison to check that the activity is possible using accessible material and the existing model without additional technical prerequisites. A source-access or sample-reasoning check is not a learner trial, real independent reviewer assessment or measured workload. Run applicable SEF integrity, current-curriculum, inventory, links, Markdown, public-boundary, DCO and Toolkit/consumer checks on the actual implementation revision.

**Bounded source-reasoning feasibility check (2026-12-01):** The [Computer History Museum microprocessor account](https://www.computerhistory.org/siliconengine/microprocessor-integrates-cpu-function-onto-a-single-chip/) describes the 1971 Intel 4004 CPU as one component of a multi-chip system. The [IPSJ NEC PC-8001 account](https://museum.ipsj.or.jp/en/computer/personal/0001.html) documents a 1979 modular personal computer with ROM BASIC, keyboard and optional peripherals. Compare processor integration with a later interactive system context; instruction decoding, stored state and device interaction remain conceptually relevant to the teaching model. The latter documented interface suggests a lower barrier for a beginner with access to the equipment, but neither source establishes affordability, equal access, adoption rates or direct causation between these particular products. The reference-machine trace remains an illustrative conceptual link, not evidence that either historical machine implemented the course ISA. This is a source review and sample reasoning only, not a learner submission, independent assessment, timing trial or tool-access guarantee.

## 9. Open questions

Whether actual beginners can complete the comparison in the proposed time, obtain accessible credible sources without internet, and explain their inference under independent review. Resolve through real learner/reviewer evidence; no readiness or audit acceptance claim is made here.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/314#issuecomment-7317646977)
- **Rationale:** Integrate source-backed historical and societal reasoning in existing SEF1 model evidence, preserving technical mastery, beginner entry and distinct professional responsibilities.
- **Conditions:** Separate recorded public decision and reviewed implementation; exact predecessor and applicable validation, actual independent academic review and learner/reviewer workload remain separate.
- **Implementation pull request:** pending
