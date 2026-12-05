# Evidence Rules

This document defines the evidence needed to support OEE learning outcomes,
course completion, and truthful engineering claims. Evidence demonstrates
capability; completing a prescribed list of activities does not, by itself,
demonstrate capability. Course-readiness promotion thresholds are defined in
[Status Labels](status-labels.md).

## 1. Required outcomes and assessment evidence

An outcome evaluation MUST be:

- **Observable:** a reviewer can inspect a performance, explanation, or artifact.
- **Decidable:** published criteria distinguish acceptable from unacceptable work.
- **Relevant:** the evidence actually measures the claimed outcome.
- **Substantive:** completion requires the intended capability, not memorized
  terminology or unexplained copied work.
- **Bounded:** assumptions, limitations, and claims not established by the
  evidence are made clear when relevant.

Each required course outcome MUST be traceable to one or more required
summative assessments. A single substantial artifact MAY establish multiple
outcomes when its evaluation criteria support each claim. Evaluators MUST
NOT claim an outcome was demonstrated merely because an assessment ID
references it.

A course MUST publish required assessments, success criteria, and evidence
expectations in advance. The public requirements MUST support independent
study and review without a paid service or proprietary grading system.

## 2. Course completion

A learner completes a course only when:

1. All required outcomes have been demonstrated against the published criteria.
2. Every required summative evaluation has an inspectable decision and its
   stipulated supporting evidence.
3. Required reproducibility, explanation, and limitations requirements
   applicable to the work are met.
4. For a `project` course, the published project deliverables and an
   appropriate technical defense have been evaluated.

A course MAY require multiple evaluations for an outcome when justified,
provided the combined evidence requirements are explicit and published.

The [Course Format](course-format.md) governs whether activities and
integrated demonstrations are required. An author SHOULD avoid duplicated
summative work where existing evidence adequately measures the same
capability.

Optional practice, formative feedback, self-checks, reading, attendance, and
time spent are not mandatory completion requirements unless the course has
explicitly and justifiably designated a relevant evaluated performance as
required evidence. No ordinary activity checkmark, attendance log, or
unsupported assertion can alone establish completion.

A project defense MAY be live, recorded, written, or conducted through
another reviewable format suitable for evaluating authorship, reasoning,
design choices, verification, results, and limitations. Its evaluation
criteria MUST be published.

## 3. Proportionate evidence for assessed work

Evidence obligations MUST be proportionate to the size, risks, and
claims of the evaluated work. Small conceptual or practice activities
MUST NOT universally require a full lab report, build log, environmental
inventory, or technical retrospective.

### 3.1 Traceability

A required evidence record MUST identify the course and assessment
requirements it supports and provide the artifact, explanation, or
performance record needed for review. For revised courses with stable
identifiers, the record SHOULD include the course revision, assessment
ID, evaluated outcome IDs, decision, and supporting evidence reference.
Where version control is used, a relevant repository and commit SHOULD
be identified.

### 3.2 Reproducibility

When an executable result is used as required evidence, the implementation
MUST be reproducible from a clean checkout or equivalent clean state
through documented instructions, subject to disclosed environment
assumptions. Instructions MUST NOT depend on undocumented private files,
hidden configuration, or unexplained manual steps.

Non-executable conceptual, mathematical, design, or analytical work
MAY be evaluated through a reviewable solution, explanation, derivation,
or observed performance. These do not require an artificial executable
artifact.

### 3.3 Verification and testing

Where code is assessed, evidence SHOULD include applicable normal,
boundary, invalid-input, and failure cases. Claims about reliability,
performance, security, or correctness MUST be limited to what the
verification actually establishes.

Expected and observed behavior MUST be distinguishable. An automated
software test establishes the tested behavior, not necessarily the
learner's independent understanding; a reviewer MUST seek additional
evidence when that understanding is a required outcome.

### 3.4 Environment and limitations

A required record MUST identify environment details when they materially
affect reproduction or interpretation. This MAY include operating system,
hardware, compiler, runtime, dependencies, commands, build flags, seeds,
and measurement conditions as applicable.

A substantive report MUST disclose material assumptions, limitations,
and unresolved problems. Performance or benchmark claims SHOULD state
sufficient methodology, repetitions, and variability to interpret them.
Irrelevant environment inventory MUST NOT be imposed by default.

### 3.5 Engineering reasoning and reflection

Substantial engineering work MUST provide an appropriate explanation of
meaningful design trade-offs, failures, corrections, changed assumptions,
or limitations when these affect the claim being evaluated. A project
course MUST contain a reviewable explanation of the learner's technical
decisions as part of its defense.

A course MAY request a retrospective when it evaluates a relevant
outcome. It MUST NOT demand a formulaic retrospective for every small
exercise or lab regardless of educational purpose.

## 4. Evidence that is insufficient on its own

The following do not independently establish mastery or completion:

- A checkbox, attendance record, or statement of understanding.
- An assertion that an activity was performed without the required result.
- Pasted output without the context needed to interpret it.
- A demonstration dependent on unexplained local configuration.
- A passing test used to imply untested properties or knowledge.
- A benchmark with no meaningful measurement context.
- A project report hiding relevant unresolved failures or limitations.
- An inaccessible record when the intended reviewer requires access.

These materials MAY provide supporting context but MUST NOT replace
the required outcome demonstration.

## 5. Records, revisions, and privacy

An assessment result SHOULD identify the applicable specification version,
course revision, assessment ID, evaluated outcomes, evidence location,
decision, and reviewer or evaluator as relevant. A record MUST state
material access restrictions affecting review.

Completed work MUST remain interpretable against the requirements in force
when it was assessed. A new course revision MUST NOT silently mark
historical learners as newly complete or incomplete; any needed
re-evaluation MUST be explicit and justified by the changed outcomes or
criteria.

Learners and reviewers MUST NOT publish secrets or private learner
information simply to satisfy an evidence requirement. Sensitive records
SHOULD be redacted, access-controlled, or summarized as appropriate,
while retaining sufficient inspectable material for the intended reviewer.
A public status claim MUST NOT rely on evidence unavailable to its
intended reviewer.

## 6. Evidence and course status

Course-readiness labels describe the evidence for the educational
course definition, not an individual learner's completion. The
authoritative promotion thresholds, records, reviewer requirements,
and reassessment rules are defined in [Status Labels](status-labels.md).

The assessment evidence supporting a promotion remains subject to the
integrity, reproducibility, revision, and privacy requirements in this
document. A learner's completion record alone does not establish that
the course qualifies for a higher readiness label.

## 7. Assessment integrity and implementation independence

Course authors MUST identify what is being assessed and the evidence
sufficient for a valid decision. Public assessment requirements MUST NOT
depend on an undocumented grading implementation. Exact reusable exam
items, private challenge variants, answer keys, and grading algorithms
do not have to be publicly disclosed if equivalent public-required
work and success criteria are available.

Implementations MAY add formative practice, unseen equivalent
summative variants, automated grading, or reviewer feedback. They
MUST preserve OEE's published outcome requirements when claiming
completion of the canonical course. Where automated evaluation is
used, the record SHOULD retain its relevant context; an automated
result MUST NOT be represented as proof of properties or abilities
not actually evaluated.

These rules govern educational and evidentiary expectations, not
a mandatory commercial assessment service or technology.

## 8. Assistance profiles and learner ownership

Assistance permissions apply to an assessed capability, not to the learner's
proficiency, course status, or entire course by default. These requirements
apply to newly authored or explicitly migrated assessment contracts under the
adoption boundary in §8.6.

### 8.1 Profiles and assessed contributions

An **assistance profile** is a published boundary on help for a required
assessment or an identified criterion group within it. An **assessed
contribution** is the performance, reasoning, or artifact for which individual
capability is claimed. **Material assistance** supplies or substantially
changes reasoning, decisions, implementation, or verification relevant to
that claim. Human and machine assistance are subject to the same attribution
principle. Documentation, compilers, libraries, test tools, and accessibility
supports are not automatically material assistance; their role depends on
the criterion.

| Profile | Permission | Individual evidence |
| --- | --- | --- |
| `independent` | The learner personally performs the assessed capability. Published reference resources and non-substitutive supports may be used; no other person or system supplies the assessed solution or reasoning. | Direct performance, derivation, implementation, explanation, or other stipulated evidence under the stated restrictions. |
| `collaborative` | Published scope permits material contributions, hints, critique, or joint implementation by people or tools. | Attributable learner contribution and individual demonstration of every claimed criterion; distinguish shared from personal work. |
| `delegated` | Published scope permits another party or system to perform specified work, including substantial implementation. | Learner demonstration of required specification, authority, integration, verification, correction, and decisions to the extent assessed; delegated output alone cannot establish personally required implementation or reasoning. |

Profiles MUST NOT override the published outcomes, work, criteria, or evidence.
Delegation of the entire assessed capability is insufficient even when other
work may be delegated. Profiles are not grades, ranks, prerequisites, readiness
labels, or certifications of authorship. Independent performance does not
exclude legitimate references, non-substitutive supports, or prior learning.

### 8.2 Published assistance boundaries

Before assessed work begins, the course author MUST publish:

- The permitted profile for each required assessment or each identifiable
  criterion group, the contribution the learner must personally demonstrate,
  and the assistance permitted or disallowed.
- Material restrictions on resources, timing, third-party interaction, or
  tool execution necessary for the claim, their rationale, and an accessible,
  lawful review route.
- The required ownership evidence and proportionate disclosure.

A single assessment MAY use different profiles for distinct portions.
Each group MUST identify the corresponding public criterion. Permissions
for one group MUST NOT be applied to another. An ambiguous or conflicting
boundary MUST be clarified before enforcement, not resolved by assuming the
most restrictive or permissive profile. Formative practice MAY use different
assistance conditions. Restrictions MUST be proportionate to the capability,
not blanket bans on learning resources.

For non-AI-specific outcomes, a route without AI use MUST be available.
Where the required capability genuinely involves an AI mechanism, evidence
MUST include the actual required mechanism or authentic evidence explicitly
permitted by the published contract; invented transcripts or hypothetical
tool effects do not establish it. No particular paid provider, proprietary
grader, model, or hosted account MAY be required. Free, local, or lawfully
supplied alternatives MAY be used when they establish the same published
criterion.

### 8.3 Proportionate disclosure

For material assistance the learner MUST provide enough attribution to
distinguish personally performed work from assisted or delegated work.
The record MUST identify the assessed criterion and revision, the kind
and scope of assistance, affected work or evidence, learner decisions
and verification, and material limitations. Identify the relevant source,
tool, model, or version when known and needed to interpret or reproduce
the evidence; record unknown identities honestly. Attribute human
contributions without unnecessary publication of names or private
communications. Ordinary non-material tool use does not require exhaustive
logging. A declaration of no material assistance is not proof of independence.

A reviewer MAY request targeted evidence for a specific unsupported claim
within the published criteria and privacy boundaries. Full prompts, chats,
screen recordings, keystrokes, telemetry, invasive monitoring, and proprietary
detection scores MUST NOT be universal submission or acceptance requirements.
The privacy requirements in §5 apply. Assistance permissions do not authorize
disclosure of restricted information, unsafe operations, or infringement of
third-party rights. Applicable attribution and licenses MUST be preserved.

### 8.4 Individual ownership and equivalent defense

The evaluator MUST identify evidence attributable to the learner for each
criterion and evaluate the published success condition. Artifact correctness,
assistance compliance, and individual demonstrated capability are distinct
questions. A green test, declaration of authorship, fluent explanation, or
detection score alone is insufficient to establish individual mastery.
A probabilistic authorship classifier MUST NOT be decisive evidence of
misconduct or mastery.

Where published criteria require ownership or unfamiliar transfer, the
evaluator MUST use evidence that actually demonstrates the claimed
capability. A bounded equivalent task or defense may involve an independently
derived expected result, a justified decision, a prediction of changed
behavior, diagnosis and correction, safe refusal, or demonstration of
the personally required mechanism. Reviewing a generated implementation
does not establish personally required implementation competence.
Existing artifacts and defenses SHOULD be reused when sufficient.
No additional project, oral exam, or fixed number of challenges is required
by this section.

A defense MAY be written, live, recorded, or otherwise inspectable.
Non-substitutive accessibility supports MAY be used consistently with the
claim. Independence concerns substitution for the assessed contribution,
not physical isolation, speed, speech, or disability. An accommodation MUST
preserve the published criterion; unresolved equivalence MUST be handled
through the applicable published review process rather than an ad hoc
downgrade.

### 8.5 Assessment decisions

The evaluator MUST record the applicable profile and scope, assessed
contribution, evidence reference, criterion-level decision and rationale,
relevant assistance and limitations, and unresolved discrepancies.
If evidence is insufficient, the relevant criterion MUST be recorded as
not demonstrated or pending further evidence under the applicable assessment
process. Insufficient evidence alone MUST NOT be treated as misconduct.
If assistance breached a published restriction, the evaluator MUST retain
the record, identify the affected criterion, and allow fair equivalent
reassessment or the applicable review process.

Neither artifact scores, disclosures, nor profile selection establish
completion without the required outcome evidence in §2. Existing reviewer
independence and qualification requirements remain in force. An AI output
is not a qualified independent reviewer sign-off.

### 8.6 Adoption and revision boundaries

The effective source for this section is the reviewed and merged normative
implementation of [RFC 0030](../rfcs/0030-assistance-and-learner-ownership.md)
in the OEE `v0.2.0` draft. Identify the applicable specification revision
as well as the course revision in assessment records. This adoption does
not publish a new format version or release.

Newly authored required assessments and explicitly migrated assessment
contracts MUST apply §§8.1–8.5. Existing contracts continue under their
published requirements until explicitly reviewed and migrated. An absent
profile is not unrestricted permission; existing independent requirements
and source-permitted alternatives remain in force. Do not infer a profile
for an unchanged contract or impose these new disclosure obligations
retrospectively. Material changes require the applicable stable-identifier
and governance treatment in [Course Format](course-format.md).

No historical learner result, course status, conformance claim, or consumer
pin is automatically upgraded or invalidated. Reassess changed claims
against their actual requirements. Downstream adoption and any machine-readable
contract changes require separate review. Existing readiness thresholds in
[Status Labels](status-labels.md) are unchanged.

## 9. Accommodation and equivalent assessment routes

An **access barrier** is a condition of content, interaction, resource access or evaluation that prevents or materially obstructs a learner from demonstrating the published capability. An **accommodation** changes a means, environment, timing or support used to demonstrate that capability. An **equivalent assessment route** changes task presentation, permitted interaction, fixture, evidence format or review modality while preserving the relevant published requirements. An **essential criterion** is one whose removal changes the capability or validity of the claim, rather than an arbitrary preferred interface or delivery method.

Accessibility and affordability are related but distinct. A free interface may still be inaccessible; a paid or high-resource alternative cannot be the only path to a mandatory requirement. An accommodation does not itself establish completion, readiness, conformance or a lower standard.

### 9.1 Criterion-preserving equivalence

When approving an alternative, an evaluator MUST establish and record:

1. The original assessment, course/specification revision, evaluated outcome and criterion.
2. The access barrier and whether the original modality, resource, timing or interaction is essential to the claim.
3. The alternative task and actual observable evidence, including applicable negative cases, reproduction, safety and individual ownership.
4. Why the evidence measures the same capability to the same published success condition without introducing a new unapproved requirement or removing an essential one.
5. Applicable assistance permissions under Evidence Rules §8, the review decision and any limitations.

Equivalent does not mean identical artifacts, equal elapsed time, identical tools or identical presentation. It means the same assessed capability, substantive depth and acceptance conditions. An alternative MUST preserve the original criterion and the ability to distinguish success from failure. Equivalent resources MUST preserve actual execution and observable effects when those are required. A simulated, prerecorded or hypothetical result is acceptable only to the extent permitted by the source contract and the claim it can actually establish.

If the assessed capability itself requires a particular sensory observation, interaction, real environment, timed behavior, authorization or device, do not waive it through accommodation. Examine assistive representation, accessible controls, lawful equivalent equipment or another valid performance. If no valid route is currently established, record the criterion as pending or not demonstrated and route the unresolved barrier for review; do not invent an equivalent outcome, penalize the learner for an unrelated access barrier, or award completion on insufficient evidence.

### 9.2 Requests, review and privacy

A learner MUST be able to identify an access barrier and request a criterion-preserving route through an understandable accessible process. Course authors SHOULD publish known alternative routes and the scope of accepted supports in advance. Implementations that offer assessment MUST identify the responsible reviewer or review route, how requests and disagreements are handled, and how an unresolved barrier affects submission or review. The process MUST be available without mandatory purchase of a particular platform; independent study MAY use public criteria and an appropriately qualified reviewer rather than a hosted accommodation service.

Request only the functional constraint and evidence necessary to decide the route. Medical diagnoses, disability documentation, private communications or sensitive personal records MUST NOT be universal OEE evidence requirements. Keep restricted accommodation records separate from public learner evidence; disclose only the relevant adjustment and its impact on the assessed claim to the intended reviewer, with applicable privacy protections. This does not override lawful institutional obligations or authorize public exposure of sensitive records.

Assess the proposed support against the applicable assistance profile. Non-substitutive assistive technology, transcription of a learner's own reasoning, an accessible input device or equivalent communication support does not inherently violate independent performance. A support that supplies the required solution or reasoning is material assistance and MUST be judged under the published profile. Do not assume that every use of AI is assistive or that every assistive tool supplies the assessed capability. For unchanged existing assessments, preserve their actual published assistance and evidence conditions under RFC 0030's transition.

The reviewer MUST communicate the decision, criterion, reason and available reconsideration or equivalent reassessment route. If a request cannot be resolved without changing the normative requirement, record the specific barrier and seek the appropriate public review without disclosing private learner details. No course-specific waiver of binding requirements, automatic rejection based on disability or unsupported completion is permitted.
