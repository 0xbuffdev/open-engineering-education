# Conformance

**Specification status:** Draft, version `v0.2.0`.

This document establishes a provisional baseline for assessing whether a
course, program, or implementation meets Open Engineering Education (OEE)
requirements. It describes the review criteria for the published `v0.2.0`
draft, not the history of how those requirements were adopted.

An assessment MUST state its specification version and scope.
Conformance to a draft version MUST be described as such; a limited
review MUST NOT imply a broader certification or endorsement.

## 1. Conformance scopes

A conformance assessment MUST identify the scope:

- **Course:** one versioned course definition, required evaluations,
  and evidence conditions.
- **Program:** a named program and all required courses in its scope.
- **Implementation:** a system or process applying specified OEE
  requirements.

Conformance at one scope MUST NOT be presented as conformance at another.

## 2. States and records

| State | Meaning |
| --- | --- |
| `not-assessed` | No documented assessment for the stated version and scope |
| `conforming` | All applicable requirements are met within the assessed scope |
| `non-conforming` | At least one applicable mandatory requirement is unmet |

A finding MUST be supported by a review record identifying version,
scope, date, reviewer, evidence, and findings. An unassessed course or
implementation MUST NOT be described as conforming by implication.

## 3. Course-level requirements

A course may be assessed as conforming to this version only when the
reviewer checks the applicable published requirements, including:

1. Metadata and catalog consistency under [Course Format](course-format.md)
   (§§1 and 9).
2. All required course sections and their substantive contents under
   Course Format (§2).
3. Observable outcomes, stable identifiers, and required outcome
   traceability under Course Format (§3).
4. Identified summative assessments, published work and success criteria,
   and required evidence under Course Format (§5).
5. Substantive outcome coverage: the reviewer evaluates whether the
   required assessments can actually demonstrate every claimed outcome,
   not just whether IDs match (Course Format §5 and
   [Evidence Rules](evidence-rules.md) §1).
6. Coherent modules and learning sequences, with appropriate activity
   choices and distinctions between required and optional work
   (Course Format §4).
7. Proportionate, non-duplicative evaluation and evidence requirements
   (Course Format §§5–8 and Evidence Rules §§2–3).
8. Applicable practical-work, verification, reproduction, and
   evidence obligations (Course Format §6 and Evidence Rules §3).
9. Project deliverables, evaluation criteria, and a reviewable defense
   when assessing a `project` course (Course Format §7).
10. Evidence-supported course status, accurate published claims,
    valid internal links, and consistency with the applicable
    specification ([Status Labels](status-labels.md), Course Format §9,
    and [Implementation Boundary](implementation-boundary.md)).

For contracts within the adoption scope of [Evidence Rules](evidence-rules.md#8-assistance-profiles-and-learner-ownership)
§8, review the published assistance boundaries, individual ownership and
proportionate disclosure requirements. Apply the transition in §8.6; the
absence of a new profile declaration in an unchanged existing assessment
does not alone establish non-conformance or unrestricted permission.

This checklist guides conformance review; it does not add a second
set of authoring or assessment requirements. The linked normative
documents remain authoritative. Integration SHOULD be assessed when
required outcomes depend on combining capabilities.

A structural validator MAY help verify IDs, sections, links, and
references, but it cannot establish whether an assessment actually
measures an outcome. Course conformance requires manual or otherwise
defensible substantive review of the evaluation design.

A course's format conformance does not by itself justify `tested`
or `verified` status.

## 4. Program-level requirements

A program may be assessed as conforming only when:

1. Its program definition and course catalog agree.
2. All required courses and unique course codes are identified.
3. Titles, course relationships, prerequisites, order, and durations
   are internally consistent.
4. Required courses exist and meet the applicable course-level
   requirements for the stated specification version.
5. Cross-course dependencies are valid and stated program capabilities
   are supported by the curriculum's evidence requirements.
6. Program-level claims do not exceed the scope and strength of
   supporting course evidence.

If a required course does not meet a mandatory requirement for the
version under review, the program MUST NOT be described as fully
conforming. Individual course assessments MAY be reported separately
with their correct version and scope.

## 5. Implementation-level requirements

An implementation may be assessed as conforming only when:

1. It represents required public outcomes, assessment criteria,
   and evidence rules without silently changing their meaning.
2. It distinguishes canonical completion requirements from its own
   instruction, formative practice, optional resources, and product
   features.
3. It does not assert demonstrated outcomes from attendance, lesson
   consumption, unchecked activity completion, or unrelated scores.
4. It evaluates required outcomes with criteria equivalent to the
   canonical published requirements, even when using unseen variants
   or local tooling.
5. It represents relevant evidence and status labels accurately
   for the functions it claims to implement.
6. Its documented evaluation method, limitations, and observed
   behavior support the precise scope of its conformance claim.

Where applicable under Evidence Rules §8, implementations MUST preserve
the assessment's permitted assistance scope, attributable individual
evidence, and criterion-level decisions. They MUST NOT infer individual
competence from artifact correctness or profile selection alone.

An implementation need not automate every OEE requirement. It MUST
disclose manual responsibilities and unsupported capabilities.
No platform-specific service, including 0xNAND, is required to study,
implement, or assess the public curriculum.

A supporting tool MUST NOT claim full implementation conformance
solely because it validates one aspect of OEE.

## 6. Review record

A review SHOULD record:

- The precise specification version and course revision, when relevant.
- The scope and included files, components, or assessments.
- The review date, reviewer, criteria, and evidence inspected.
- Findings about actual outcome coverage and evaluation validity.
- Findings about portability, reproduction, and implementation independence.
- Any exceptions, unresolved issues, decision, and justification.

For assessments within the adoption scope of Evidence Rules §8, the
review record MUST identify the applicable specification revision, course
revision, and assistance requirements actually assessed. Do not infer
conformance to a revised contract from an earlier assessment record.

A documented exception to a `SHOULD` requirement MUST be justified.
A `MUST` requirement cannot be waived through an exception.

## 7. Current course sources and revision evidence

Active course definitions follow the `v0.2.0` outcome and assessment
contract. A course claiming `v0.2.0` conformance MUST meet the required
identifier, coverage, evidence, and evaluation rules. Unsupported source
formats do not provide another conformance path.

Past course and assessment records MAY remain published for attribution
and review. Their availability does not make them supported active course
sources or establish current conformance. A learner's recorded result
MUST remain interpretable against the course revision and requirements
that were actually evaluated. Reclassifying a result requires substantive
re-evaluation when outcomes or success criteria materially change.
Tooling and consumer updates SHOULD be documented, reviewable,
and non-destructive.

## 8. Public claims

Public conformance claims MUST identify their version, assessed scope,
and draft status. Nothing in OEE conformance alone constitutes
professional accreditation, proof of employment readiness, or mastery
outside the capabilities assessed. An implementation MUST NOT imply
endorsement or certification beyond the available evidence.

## 9. Change control

Future normative changes MUST follow the
[RFC process](../rfcs/README.md). Changes MUST document implications
for curriculum authors, downstream implementations, historical learner
records, and previously assessed conformance.

## 10. Accessibility review and prospective adoption

Authors and implementations MUST document the applicable scope, revision, required path, evaluation method, findings, unresolved barriers and actual evidence. Include manual inspection or interaction testing where the claim cannot be established through automation. Automated checks MAY assist, but a score or tool result alone cannot establish accessibility, WCAG conformance or assessment equivalence. Involve relevant users and assistive technologies where feasible and disclose untested configurations. Do not claim all disabilities, environments or learner experiences are covered.

Use the existing Conformance distinction between justified SHOULD exceptions, unmet MUST requirements and unassessed scope. A documented alternative route must actually satisfy the same required criterion. A temporary access barrier, unavailable device, inaccessible third-party dependency or reviewer limitation is a reason to investigate, remediate or hold a claim, not a conformance waiver. If a genuine normative exception beyond these requirements is needed, follow public RFC governance.

The requirements of [Course Format §11](course-format.md), [Evidence Rules §9](evidence-rules.md) and [Implementation Boundary §8](implementation-boundary.md) take effect at the reviewed merge revision implementing RFC 0031 in the current draft. Apply them to new or explicitly migrated course and assessment source, and to required paths covered by implementation claims against that revision or a successor. Assess historical evidence against its actual course and specification revisions. Do not require retrospective logs or disclosures, automatically credit alternative work, or change readiness labels. Existing resource, privacy, safety and evidence obligations continue.
