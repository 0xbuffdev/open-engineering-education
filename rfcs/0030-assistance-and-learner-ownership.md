# RFC 0030: Assistance profiles and learner ownership

- **Status:** `accepted`
- **Author:** OEE proposal contributor (AI-assisted draft for steward review)
- **Created:** 2026-12-05
- **Last updated:** 2026-12-05
- **Related issue:** none
- **Affected specification version:** `v0.2.0` draft; prospective adoption at merged normative source revision

## 1. Summary

Define permitted assistance at the level of an assessed capability, not a learner, tool, course status or proficiency rank. Introduce independent, collaborative and delegated profiles, proportionate disclosure and a criterion-linked ownership decision. Preserve the existing requirement to demonstrate every outcome. A permitted generated artifact does not establish a capability the learner did not demonstrate. No requirement takes effect until the corresponding normative implementation is reviewed and merged.

## 2. Problem

The [Evidence Rules](../spec/evidence-rules.md) already distinguish an artifact from the learner's understanding, require independently inspectable evidence, and permit equivalent reviewable technical defenses. The [Course Format](../spec/course-format.md) publishes Work, Criteria and Evidence, but neither document defines a common assistance vocabulary, how to evaluate mixed assistance, or what to do when an artifact cannot support the attributed individual claim. Existing courses already make meaningful distinctions: [SEF9](../curriculum/SEF/SEF9.md) requires genuine attributable assistant proposal and verification work; [SEF10](../curriculum/SEF/SEF10.md) requires ownership and defense. Applying a universal ban or unrestricted permission would contradict some of these responsibilities.

A learner can produce correct software using an agent without demonstrating independently required implementation, and an unassisted learner can still submit faulty work. Conversely, delegation and review are real engineering capabilities when explicitly assessed. Independent study, institutional teaching, open-source collaboration and tools must apply the same public success criteria. There is no evidence here that any one assistance policy improves all outcomes.

### Research basis and limitations

- [TEQSA, Assessment reform for the age of artificial intelligence (2023)](https://www.teqsa.gov.au/guides-resources/resources/corporate-publications/assessment-reform-age-artificial-intelligence): assurance of learning and preparation for AI-enabled practice motivate separating the claim from tool permission.
- [UNESCO, Guidance for generative AI in education and research (2023)](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research): human agency, access and privacy motivate proportionate, provider-neutral evidence rather than surveillance.
- [AI Assessment Scale, project and framework](https://aiassessmentscale.com/): differentiated assessment permissions are a useful design precedent. This proposal is not an adaptation of its five-level scale; the OEE profiles concern human and machine assistance and criterion-specific attribution, not a ladder of AI usage.

These references inform the design; they are not normative OEE authorities, evidence of OEE pilot effectiveness, or a claim of external endorsement.

## 3. Proposed change

### 3.1 Definitions and profile contract

The following wording is proposed for Evidence Rules, with a narrow cross-reference in Course Format and Conformance. Uppercase requirement words describe proposed requirements only.

An **assistance profile** is a published boundary on help for a named required assessment or an explicitly identified portion of it. An **assessed contribution** is the performance, reasoning or artifact for which individual capability is claimed. Material assistance is help that supplies or substantially changes reasoning, decisions, implementation, or verification relevant to the claim. Ordinary documentation, compilers, libraries, test tools and accessibility supports are not automatically material assistance; their role depends on the criterion. Human and machine assistance are subject to the same attribution principle.

| Profile ID | Permission | Individual evidence |
| --- | --- | --- |
| `independent` | Learner personally performs the named assessed capability; published reference resources and non-substitutive supports may be used. No other person or system supplies the assessed solution or reasoning. | Direct performance, derivation, implementation, explanation or other stipulated evidence under the stated restrictions. |
| `collaborative` | Published scope permits material contributions, hints, critique or joint implementation from humans or tools. | Attributable learner contribution and individual demonstration of every claimed criterion; identify shared versus personal work. |
| `delegated` | Published scope permits another party or system to perform specified work, including substantial implementation. | Learner demonstrates the required specification, authority, integration, verification, correction and decisions to the extent those are the assessed competencies; delegated output alone cannot establish personally required implementation or reasoning. |

The profiles are not grades, rankings, prerequisite levels, readiness labels or certification of authorship. They MUST NOT override the actual outcome, work, criteria or evidence. Delegation of the entire assessed capability is insufficient even when the profile allows delegation of other work. An independent performance is not a claim that no compiler, reference, accessibility technology or legitimate prior learning was used.

### 3.2 Published assessment policy and mixed profiles

For newly authored or explicitly migrated assessment contracts after adoption, course authors MUST publish, before assessed work begins:

- The permitted profile for the assessment or each identifiable criterion group, including which contribution must be personally demonstrated and which help is permitted or disallowed.
- Any material restriction on resources, timing, third-party interaction or tool execution that is necessary for the claim, with rationale and an accessible, lawful review route.
- The ownership evidence and proportionate disclosure required for the claim.

Use the existing Work, Criteria and Evidence structure; a machine-readable grammar or mandatory metadata field is not introduced by this RFC. A single assessment may use different profiles for distinct portions (for example, delegated integration followed by independent prediction and repair). Each group MUST identify the corresponding public criterion; permissions in one group do not transfer into another. A conflict or ambiguity MUST be clarified before enforcement, not resolved by guessing the most restrictive or permissive profile. Do not silently reinterpret existing assessments that lack explicit profile declarations.

Formative practice MAY use different assistance conditions from summative work. Restrictions MUST be proportionate to the competency and not blanket bans on learning resources. Where existing required work genuinely assesses use of an AI mechanism, an actual permitted mechanism or source-permitted authentic evidence is necessary; a hypothetical transcript is not equivalent. No mandatory paid provider, proprietary grader, particular model or hosted account. For non-AI-specific outcomes a learner MUST have a route that does not require AI use. Equivalent free/local or lawful supplied resources may be used only where they establish the same published criterion.

### 3.3 Disclosure and contribution evidence

For material assistance, the learner MUST provide enough attribution to distinguish the personally performed work from assisted or delegated contributions. A proportionate record identifies the assessment/criterion and revision, assistance kind and scope, the affected work or evidence, learner decisions and verification, and any material limitations. Identify relevant source/tool/model/version when known and needed for interpretation or reproduction; record unknown rather than inventing identity. Identify human contributions without unnecessarily publishing names or private communications. Ordinary non-material tool use does not require exhaustive logging. A declaration of no material assistance is not proof of independence.

A reviewer MAY request targeted additional evidence for a specific unsupported claim, subject to the public criteria and privacy boundaries. Full prompts, chats, screen recordings, keystrokes, telemetry, invasive monitoring and proprietary detection scores MUST NOT be universal submission or acceptance requirements. No secret or restricted data disclosure is required. Preserve attribution and applicable licenses; permission to delegate is not authorization to expose data, run an unsafe operation or violate third-party rights.

### 3.4 Ownership and assessment decision

For each criterion the evaluator MUST identify evidence attributable to the learner and evaluate the published success condition. Artifact correctness, assistance compliance and individual demonstrated capability are distinct questions. A green test, a claimed authorship declaration, fluent explanation or a tool's detection score alone is insufficient to infer individual mastery. The evaluator MUST NOT use a probabilistic authorship classifier as decisive evidence of misconduct or mastery.

Where existing criteria require ownership or unfamiliar transfer, use a bounded equivalent task or defense: independently derive an expected result, explain a meaningful decision, predict a changed case, diagnose or correct a defect, justify a safe refusal, or demonstrate the personally required mechanism. The chosen form MUST actually measure the claimed capability; reviewing a generated parser is not equivalent to implementing one when implementation is required. Reuse existing artifacts and defenses when sufficient; do not mandate an additional project, oral exam or arbitrary number of challenges.

A defense MAY be written, live, recorded or otherwise inspectable, using accessibility supports consistent with the claim. Independence concerns substitution for the assessed capability, not physical isolation, speed, speech or disability. An accommodation MUST preserve the criterion; unresolved equivalence is handled through the applicable published process rather than an ad hoc downgrade. This RFC does not settle all accommodation policies.

The reviewer records the applicable profile and scope, assessed contribution, evidence reference, criterion-level decision and rationale, relevant assistance or limitations, and unresolved discrepancies. If evidence is insufficient, mark the relevant criterion not demonstrated or pending further evidence under the applicable assessment process; do not automatically label misconduct. If assistance breached a published restriction, retain the record, explain the relevant criterion and allow a fair equivalent reassessment or applicable review process. No automatic course completion from artifact score, disclosure or profile selection. Keep reviewer independence requirements exactly as established by the applicable course and readiness rules; an AI output is not a qualified independent reviewer sign-off.

### 3.5 Concrete decision examples (non-normative)

| Case | Evidence | Expected decision boundary |
| --- | --- | --- |
| Independent mathematical derivation | Agent provides derivation; learner copies correct result | Result alone insufficient for independent derivation; obtain equivalent permitted demonstration. |
| Independent code task with screen reader | Learner authors required algorithm, assistive technology reads interface | Do not reject solely for assistive technology; evaluate algorithm and attribution. |
| Collaborative repair | Learner and assistant propose fixes; learner derives failure oracle and demonstrates own correction | Accept only the criteria supported by actual evidence; identify contributed work. |
| Delegated component | Agent writes storage engine; learner sets invariants and verifies crash recovery | May support supervision/verification, not a personally required storage-engine implementation. |
| Mixed-profile project | Delegated boilerplate; independent unfamiliar failure diagnosis | Evaluate separate portions; delegated permission does not authorize supplied diagnosis. |
| AI-specific assessment | No actual required model proposal or tool effect, only invented logs | Required actual evidence not demonstrated; no fabricated equivalence. |
| Shared team repository | All tests pass; individual contribution unknown | Hold individual claim pending attributable evidence, not automatic accusation. |
| Tool/model identity unavailable | Relevant contribution and limits disclosed; exact model unavailable | Assess whether reproduction/interpretation needs identity; record unknown, do not invent. |
| Legacy submission | Valid under earlier published requirements | Evaluate under recorded revision; no retrospective profile or transcript demand. |
| Suspicion based on detector | No criterion-specific contrary evidence | Not a sufficient adverse decision; examine actual evidence and applicable published process. |

### 3.6 Normative authority and implementation boundary

Evidence Rules owns the profile vocabulary, disclosure, ownership and decision requirements. Course Format specifies where profile scope is published within existing assessment structure. Conformance links claims to the applicable assessment revision and permitted assistance; Status Labels thresholds remain unchanged. A follow-up implementation must use reviewed normative wording. The public specification is the authority, not a private product, assessment service or tool schema. Any optional automation must preserve scope and provenance; it cannot grade individual mastery from text alone. No automatic consumer schema migration or new credential format is authorized.

## 4. Alternatives considered

| Alternative | Advantages | Limitations | Recommendation |
| --- | --- | --- | --- |
| Blanket prohibition of AI | Simple to describe | Contradicts AI-specific competencies and professional tool use; difficult to enforce fairly | Reject |
| Unrestricted tool use with artifact tests | Low friction | Cannot establish independently required performance | Reject |
| Course-wide fixed profile | Simple configuration | Mixed-capability assessments need distinct boundaries; risks duplicating work | Reject as sole mechanism |
| Detailed provider/task-specific permissions | Precise for a tool snapshot | Brittle, proprietary, quickly obsolete | Avoid universal taxonomy; allow justified local constraints |
| Criterion-scoped three-profile contract | Aligns permission with actual capability; supports mixed work and open implementations | Requires clear authoring and reviewer judgment | Prefer, subject to review |

## 5. Impact assessment

Existing courses retain all outcomes, criteria, evidence, prerequisites, graduation conditions and readiness labels. Do not mechanically assign profiles to all current courses. Where a future profile materially changes an assessment contract, apply the current stable-ID and governance rules, preserving old evidence. Implementations may add optional recording and validation after an adopted contract; no required platform dependency. Conformance remains versioned and scope-specific. No licensing or stewardship change; existing attribution and conflict obligations remain. No new mandatory tool, hardware, assessment count or paid route.

## 6. Compatibility and transition

This is a prospective normative change, not an automatic reinterpretation of historical evidence. Before enforcement, merge the specification implementation, identify its effective revision/version and provide migration guidance. Existing assessments continue under their published requirements until explicitly reviewed and migrated; do not infer unrestricted help from absence of a profile. Existing independent requirements and source-permitted alternatives stay in force. Record the actual specification and course revision for each decision; material changes require applicable public governance and assessment identity treatment. No silent repin, automatic historical credit, readiness promotion or backward runtime adapter. Downstream adoption is separately reviewed and versioned. A release decision is separate.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Correct generated artifact mistaken for mastery | Criterion-level attributable performance and changed-case defense where required. |
| Unclear restrictions or retroactive enforcement | Publish before work; record actual revision; clarify ambiguity before enforcement. |
| Surveillance or privacy harms | Proportionate evidence; no compulsory transcripts or automated authorship verdicts. |
| Disability or resource exclusion | Non-substitutive supports, equivalent review routes and no proprietary mandatory provider. |
| Reviewer workload inflation | Reuse existing evidence; target only unsupported claims; measure effort in actual pilots. |
| Delegation misrepresented as competence | Explicit personally required contribution and no blanket equivalence. |
| Unsafe or unauthorized agent execution | Retain course-specific safety, permissions and evidence boundaries. |

## 8. Validation plan

Review the proposed definitions against current Evidence Rules, Course Format, Conformance, Principles, Implementation Boundary and existing SEF9/SEF10 contracts. Check all examples above and adversarial variants: undeclared scope, conflicting mixed-profile permissions, third-party contribution ambiguity, tool/version unknown, insufficient proof, actual AI-required task, assistive technology, privacy-restricted artifact and historical revision. Require agreement on the criterion, not agreement with a detector. A reviewer should be able to explain why identical artifacts can receive different criterion decisions without inventing misconduct.

Before normative merge, review actual proposed text, explicit transition, cross-references and repository checks. If a parser/schema change is later justified, define its versioned contract and negative fixtures separately; reject unknown/missing claims only where the adopted contract requires a declaration. Do not add a grammar requirement in this proposal.

For empirical validation use actual learner and reviewer trials: record preparation, assistance scope, criterion-level agreement/disagreement, unfamiliar transfer, time and accessibility; compare with existing assessments and report failures. No observed efficacy, course promotion or reviewer availability is claimed here. The existing audit and readiness tracks remain separate.

## 9. Open questions

- Review the boundaries between non-substitutive supports and material assistance for representative mathematical, programming and agent-supervision tasks.
- Determine exact transition version and whether existing assessment format is sufficient after reviewer walkthroughs; do not mandate structured fields without evidence.
- Establish whether reviewer agreement and effort justify refinements after real trials; coordinate accommodation policy separately.

## 10. Decision

- **Decision:** Accepted for implementation ([steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/373#issuecomment-7427703710))
- **Decision date:** 2026-12-05
- **Decision-maker:** OEE steward; recorded by delegated assistant
- **Rationale:** Criterion-scoped permissions and attributable individual evidence distinguish genuine mastery from correct generated artifacts without blanket bans or proprietary assessment requirements.
- **Conditions:** Prospective adoption in the current draft by exact merged normative revision; preserve existing assessment contracts, historical evidence, and readiness thresholds. No mandatory schema, transcript, release, or downstream repin. Actual learner and independent reviewer validation remains separate.
- **Implementation pull request:** [PR #374](https://github.com/0xbuffdev/open-engineering-education/pull/374); effective only after reviewed merge
