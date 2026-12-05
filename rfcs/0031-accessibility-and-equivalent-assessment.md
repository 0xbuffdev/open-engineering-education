# RFC 0031: Accessibility and equivalent assessment routes

- **Status:** `accepted`
- **Author:** OEE proposal contributor (AI-assisted draft for steward review)
- **Created:** 2026-12-05
- **Last updated:** 2026-12-05
- **Related issue:** none
- **Affected specification version:** `v0.2.0` draft; effective at the reviewed normative merge revision

## 1. Summary

Make required learning material, assessment instructions, review interfaces and evidence routes accessible without changing the competence being assessed. Define how a learner can request an accommodation, how equivalent work is judged, and how an unresolved barrier is recorded. Establish a scoped, testable web accessibility baseline and corresponding non-web requirements. Preserve independent study, lawful resource access, individual ownership, actual engineering evidence and the existing readiness thresholds.

This is a proposed normative change. It introduces no requirement until an accepted RFC is implemented in reviewed and merged specification source.

## 2. Problem

The [Course Format](../spec/course-format.md) requires understandable public requirements and permits alternative reviewable defenses. [Evidence Rules](../spec/evidence-rules.md) requires valid evidence, protects private learner information, and now distinguishes assistance from substitution for the assessed capability. The [Design Guide](../curriculum/DESIGN-GUIDE.md) recommends accessible instruction and alternative expressions of competence. None establishes a complete testable accessibility baseline for mandatory Markdown, web and command-line assessment paths or a consistent accommodation decision record.

A learner may be able to establish algorithmic correctness without visually reading a graph, or defend an implementation in writing rather than speech. However, a verbal description of a hypothetical circuit is not necessarily evidence of constructing and testing a required circuit. An inaccessible platform or unnecessarily fixed modality can exclude a capable learner; replacing the capability with easier work can produce an unsupported completion claim. These are design risks, not a claim that every current course or implementation has an established defect.

### Reference basis

- [WCAG 2.2, W3C Recommendation of 12 December 2024](https://www.w3.org/TR/2024/REC-WCAG22-20241212/): testable accessibility requirements and the formal conditions for web conformance.
- [WCAG2ICT, W3C Group Note of 11 December 2025](https://www.w3.org/TR/2025/NOTE-wcag2ict-22-20251211/): informative guidance for applying relevant WCAG principles to non-web documents and software, including terminal interfaces. It is not itself a normative conformance standard.
- [W3C WAI evaluation guidance](https://www.w3.org/WAI/test-evaluate/): automated tools alone cannot determine accessibility; human evaluation and involvement of users are important.
- [CAST Universal Design for Learning Guidelines 3.0](https://udlguidelines.cast.org/): multiple means of representation, engagement, and action/expression motivate accessible routes without changing the assessed goal.

The proposed OEE obligations below are the decision under review, not a claim that external standards have already been adopted or that OEE has demonstrated accessibility or legal compliance.

## 3. Proposed change

### 3.1 Scope and terms

The proposed normative text belongs primarily in Evidence Rules (assessment accommodation and equivalence), Course Format (accessible public learning and assessment source), Implementation Boundary (mandatory interfaces and resource access), and Conformance (review and claim scope). The Design Guide may supply non-normative examples later. Uppercase requirement words are proposed requirements only.

An **access barrier** is a condition of content, interaction, resource access or evaluation that prevents or materially obstructs a learner from demonstrating the published capability. An **accommodation** changes a means, environment, timing or support used to demonstrate that capability. An **equivalent assessment route** changes task presentation, permitted interaction, fixture, evidence format or review modality while preserving the relevant published requirements. An **essential criterion** is one whose removal changes the capability or validity of the claim, rather than an arbitrary preferred interface or delivery method.

Accessibility and affordability are related but distinct. A free interface may still be inaccessible; a paid or high-resource alternative cannot be the only path to a mandatory requirement. An accommodation does not itself establish completion, readiness, conformance or a lower standard.

### 3.2 Accessible public curriculum and assessment source

Course authors MUST make required instructions, outcomes, success criteria, examples and evidence expectations understandable in a freely available, accessible form. Identify material platform, device, network, tool, resource and interaction assumptions before assessed work begins. When a modality or environment is essential to the capability, explain why and identify the actual permitted route; do not silently substitute a different capability.

For required Markdown or other documents, authors MUST provide:

- Meaningful heading order, descriptive links, and explicit relationships between instructions, outcomes, criteria and evidence.
- Textual or otherwise accessible equivalents for information carried only by images, diagrams, graphs, color, spatial arrangement or audio; preserve relevant labels, relationships, units and data.
- Readable and copyable code, commands, expected observations, mathematical notation and error descriptions; where rendering alone is inaccessible, provide an equivalent source or structured representation.
- Tables with meaningful headers and readable alternatives for relationships that cannot be navigated or understood through the chosen rendering.
- For required time-based media, accessible equivalents for information needed to understand and perform the work, including speech and essential non-speech information and essential visual action. A media alternative MUST NOT disclose a solution that is intentionally part of the assessment.

No particular Markdown renderer is required. A plain-text or structured alternative MAY satisfy document-level requirements when it preserves meaning, but does not excuse an inaccessible mandatory web interface. Test the actual delivery and interaction path when making claims about that path. Optional supplementary material SHOULD be accessible; it MUST NOT silently become mandatory when the accessible required path does not include its information.

### 3.3 Web interfaces and non-web interaction

An implementation claiming conformance for a web-based required learning, submission, feedback, reassessment or review path MUST make the complete required web process satisfy WCAG 2.2 Level AA, including the applicable Level A criteria and formal conformance requirements. Use the dated Recommendation identified in §2. A conforming alternate version may be used only under the Recommendation's own conditions; an unrelated text dump or accessible landing page is not sufficient. Identify page/process scope, evaluated revision, technologies and evidence. Optional features outside the stated scope do not automatically become covered by the claim; dependencies that a learner or reviewer must use are within the required process. Do not imply whole-product WCAG conformance from selected checks.

For required non-web documents, CLI, local software and other interaction paths, authors and implementations MUST identify applicable accessibility requirements by function, use WCAG2ICT guidance where relevant, and verify the following concrete OEE conditions:

| Function | Required behavior and review evidence |
| --- | --- |
| Read instructions and results | Required information is available in an accessible text or equivalent representation; verify content meaning, order, labels and errors. |
| Operate required controls | Provide a usable keyboard or equivalent assistive-input route where the interface supports such interaction; demonstrate navigation, operation, escape and recovery without traps. |
| Distinguish states | No required decision depends only on color, animation, sound or visual position; expose status, validation and errors through perceivable alternatives. |
| Terminal/CLI work | Where required, commands, options, progress, results and errors are interpretable without reliance on color, cursor animation or pointer use. Supply a documented plain-output or equivalent route where needed; preserve actual exit/result semantics and reproducible execution. |
| Time and input | Avoid arbitrary timing or input restrictions. Where timing or input modality is not essential, permit adjustment or equivalent interaction; retain genuine timed-system behavior when it is the assessed claim. |
| Evidence exchange | Allow required evidence and feedback to be read, submitted, reproduced and reviewed in a usable form without a compulsory inaccessible proprietary service. |

Do not present this non-web mapping as WCAG conformance of non-web software. Where a condition is inapplicable, record the function absent and the reason; where it is applicable but unmet, record the barrier and remediation or hold. Do not mark a known unmet mandatory requirement as an exception to a MUST. Review accessibility features and actual completion of the required workflow, not merely a settings toggle.

### 3.4 Criterion-preserving equivalence

When approving an alternative, an evaluator MUST establish and record:

1. The original assessment, course/specification revision, evaluated outcome and criterion.
2. The access barrier and whether the original modality, resource, timing or interaction is essential to the claim.
3. The alternative task and actual observable evidence, including applicable negative cases, reproduction, safety and individual ownership.
4. Why the evidence measures the same capability to the same published success condition without introducing a new unapproved requirement or removing an essential one.
5. Applicable assistance permissions under Evidence Rules §8, the review decision and any limitations.

Equivalent does not mean identical artifacts, equal elapsed time, identical tools or identical presentation. It means the same assessed capability, substantive depth and acceptance conditions. An alternative MUST preserve the original criterion and the ability to distinguish success from failure. Equivalent resources MUST preserve actual execution and observable effects when those are required. A simulated, prerecorded or hypothetical result is acceptable only to the extent permitted by the source contract and the claim it can actually establish.

If the assessed capability itself requires a particular sensory observation, interaction, real environment, timed behavior, authorization or device, do not waive it through accommodation. Examine assistive representation, accessible controls, lawful equivalent equipment or another valid performance. If no valid route is currently established, record the criterion as pending or not demonstrated and route the unresolved barrier for review; do not invent an equivalent outcome, penalize the learner for an unrelated access barrier, or award completion on insufficient evidence.

### 3.5 Accommodation process, independence and privacy

A learner MUST be able to identify an access barrier and request a criterion-preserving route through an understandable accessible process. Course authors SHOULD publish known alternative routes and the scope of accepted supports in advance. Implementations that offer assessment MUST identify the responsible reviewer or review route, how requests and disagreements are handled, and how an unresolved barrier affects submission or review. The process MUST be available without mandatory purchase of a particular platform; independent study MAY use public criteria and an appropriately qualified reviewer rather than a hosted accommodation service.

Request only the functional constraint and evidence necessary to decide the route. Medical diagnoses, disability documentation, private communications or sensitive personal records MUST NOT be universal OEE evidence requirements. Keep restricted accommodation records separate from public learner evidence; disclose only the relevant adjustment and its impact on the assessed claim to the intended reviewer, with applicable privacy protections. This does not override lawful institutional obligations or authorize public exposure of sensitive records.

Assess the proposed support against the applicable assistance profile. Non-substitutive assistive technology, transcription of a learner's own reasoning, an accessible input device or equivalent communication support does not inherently violate independent performance. A support that supplies the required solution or reasoning is material assistance and MUST be judged under the published profile. Do not assume that every use of AI is assistive or that every assistive tool supplies the assessed capability. For unchanged existing assessments, preserve their actual published assistance and evidence conditions under RFC 0030's transition.

The reviewer MUST communicate the decision, criterion, reason and available reconsideration or equivalent reassessment route. If a request cannot be resolved without changing the normative requirement, record the specific barrier and seek the appropriate public review without disclosing private learner details. No course-specific waiver of binding requirements, automatic rejection based on disability or unsupported completion is permitted.

### 3.6 Verification, exceptions and claims

Authors and implementations MUST document the applicable scope, revision, required path, evaluation method, findings, unresolved barriers and actual evidence. Include manual inspection or interaction testing where the claim cannot be established through automation. Automated checks MAY assist, but a score or tool result alone cannot establish accessibility, WCAG conformance or assessment equivalence. Involve relevant users and assistive technologies where feasible and disclose untested configurations. Do not claim all disabilities, environments or learner experiences are covered.

Use the existing Conformance distinction between justified SHOULD exceptions, unmet MUST requirements and unassessed scope. A documented alternative route must actually satisfy the same required criterion. A temporary access barrier, unavailable device, inaccessible third-party dependency or reviewer limitation is a reason to investigate, remediate or hold a claim, not a conformance waiver. If a genuine normative exception beyond this proposal is needed, follow public RFC governance.

### 3.7 Acceptance fixtures (non-normative decision cases)

These are synthetic review cases, not additional mandatory learner assignments, test results or evidence of current implementation compliance.

| Fixture | Review action | Expected result |
| --- | --- | --- |
| Diagram-only circuit instructions | Compare diagram with accessible net/connection description and actual simulator control route. | Pass content equivalence only if the same circuit can be constructed and tested; reject a description that omits wiring or substitutes hypothetical results. |
| Graph without meaningful alternative | Supply labels, values and relationships without relying on color or image alone; evaluate a changed case. | Pass representation if the same analysis remains necessary and possible; reject missing data or an answer-only description. |
| Required video-only explanation | Provide accessible equivalent covering speech and essential visual events. | Accept equivalent understanding and task access; reject captions that omit indispensable visual steps. |
| Web submission with keyboard trap | Exercise complete required submission, error and feedback process with keyboard and relevant assistive interaction. | Barrier remains even if an automated scanner passes or the landing page is accessible. |
| CLI reports failure by red text alone | Run normal and negative cases using documented plain-output route; inspect text and exit status. | Pass only if both results remain interpretable and actual behavior is unchanged. |
| Oral defense inaccessible to learner | Use reviewable written defense with equivalent unfamiliar change and ownership evidence. | Accept equivalent evidence; do not require speech if speech is not assessed. |
| Extended time for algorithm reasoning | Remove arbitrary interface timer; retain actual algorithm performance measurement. | Accept when reasoning criterion is unchanged; reject removal of required performance evidence. |
| Assistive tool transcribes learner's reasoning | Inspect actual contribution and published assistance boundary. | Non-substitutive support may preserve independence; generated solution does not establish it. |
| GPU or proprietary service unavailable | Check lawful local/equivalent environment, resource assumptions and actual required outputs. | Accept only when criterion, measurements and observed effects are preserved; otherwise hold the claim. |
| Restricted security fixture | Review accessible authorized fixture, negative case and actual control effects. | Never trade safety/authorization for access; hypothetical effects alone fail where real effects are required. |
| Accommodation request includes diagnosis | Restrict sensitive information, retain functional adjustment and decision rationale. | No universal public medical record; maintain sufficient inspectable evidence for intended reviewer. |
| No valid alternative established | Record essential criterion, attempted routes and unresolved barrier. | Pending/not demonstrated; no automatic misconduct, completion or mandatory-requirement waiver. |
| Historical assessment with no new accessibility record | Evaluate actual assessed revision and existing contract. | No retrospective obligation or automatic invalidation. |

## 4. Alternatives considered

| Alternative | Advantage | Limitation | Recommendation |
| --- | --- | --- | --- |
| General accessibility aspiration only | Minimal authoring changes | No consistent testable access or equivalence decision | Reject |
| Require WCAG AA for every artifact and device | Uniform language | Misapplies web conformance to non-web contexts and assessed artifacts | Reject |
| Allow any alternative approved by a local instructor | Flexible | Risks incomparable outcomes, hidden requirements and unequal access | Reject as sole approach |
| Prescribe one assistive technology, platform or assessment modality | Predictable tooling | Excludes valid alternatives and independent study | Reject |
| Scoped web baseline, non-web functional checks and criterion-preserving routes | Testable across implementations, preserves competence | Requires contextual review, actual testing and reviewer time | Prefer subject to review |

## 5. Impact assessment

Existing course outcomes, assessment IDs, prerequisites and readiness labels remain unchanged. Authorship and assistance requirements remain governed by RFC 0030 and existing contracts. Future authoring and explicitly migrated requirements incorporate the new baseline, and implementations must evaluate the scope they claim under the adopted revision. No blanket rewrite of all 76 courses, mandatory resource pack, universal assistive device, new assessment count, machine-readable accommodation schema or software implementation is authorized.

Evidence Rules owns equivalence and accommodation decisions; Course Format owns accessible course source; Implementation Boundary owns required interaction paths and independent implementation; Conformance owns scoped claims and review records. Status Labels and Principles remain unchanged. No licensing, credentialing or governance amendment. This RFC does not determine compliance with jurisdiction-specific disability law or accreditation requirements.

## 6. Compatibility and transition

Adopt only prospectively at a reviewed normative revision. Define effective revision and explicit transition in the implementation decision. Existing assessed evidence remains attributable to the actual version and course revision. Do not retrospectively demand accessibility logs or accommodation disclosures, silently repin consumers, or auto-credit alternative work. Existing accessibility, resource, privacy, safety and evidence obligations still apply. A newly discovered barrier may justify a bounded correction under existing governance. A material change of assessment capability requires appropriate public governance and stable-ID treatment.

Implementation accessibility claims under the new revision require actual review of the claimed path. A source validator is not a substitute for that review. No release, new source format, consumer migration or broad conformance claim follows from RFC acceptance alone.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Accommodation weakens an essential outcome | Criterion mapping, actual equivalent evidence and reasoned review. |
| Accessibility reduced to automated scanner score | Manual interaction checks and explicit scope/limitations. |
| Web criteria misapplied to CLI | WCAG2ICT guidance plus concrete functional checks, distinct claims. |
| Unnecessary disclosure of disability | Functional constraint only, restricted records and proportionate review. |
| Free alternative unavailable in practice | Verify lawful acquisition and actual execution; record unresolved barriers rather than invent access. |
| Reviewer workload or ambiguity | Publish known routes, reuse evidence and target relevant criterion; measure actual trial effort. |
| Universal retroactive migration | Prospective explicit revisions; preserve current and historical evidence. |

## 8. Validation plan

Review the proposal against current Course Format, Evidence Rules §§5, 7 and 8, Implementation Boundary, Conformance and Design Guide §10. Review each synthetic fixture, including both accepted and rejected variants; check that every route preserves the claimed outcome, actual engineering evidence, assistance conditions and lawful access. Evaluate Markdown, full required web process and CLI routes separately. Verify the distinction between formal WCAG web conformance and informative WCAG2ICT mappings.

Following acceptance, implement reviewed normative text and document-level regression checks in a separate PR. No mandatory parser or consumer change is implied. For actual accessibility claims, conduct scope-specific technical and human evaluation; measure learner and reviewer experience through existing pilot routes. Document unavailable assistive technology, user participation and unresolved cases honestly. Do not claim empirical validation from these illustrative fixtures.

## 9. Open questions

- Review exact prospective adoption boundary and transition for existing course source versus implementation conformance claims.
- Confirm representative terminal and document testing methods without mandating a particular operating system or assistive technology.
- Review independent-study accommodation decisions and disagreement routes with actual reviewers and learners.
- Establish measured resource-access and reviewer effort through existing pilot work.

## 10. Decision

- **Decision:** Accepted for implementation ([steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/376#issuecomment-7432496452))
- **Decision date:** 2026-12-05
- **Decision-maker:** OEE steward
- **Rationale:** Accessible routes preserve the assessed capability, individual ownership and published success criteria.
- **Conditions:** Prospective adoption at the reviewed normative merge revision. Evaluate actual mandatory workflows for accessibility claims and preserve historical evidence.
- **Implementation pull request:** [PR #377](https://github.com/0xbuffdev/open-engineering-education/pull/377), effective upon reviewed merge.
