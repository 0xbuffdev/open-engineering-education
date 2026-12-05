# Requests for Comments (RFCs)

RFCs document proposed changes to the requirements, governance, or public scope of Open Engineering Education (OEE). They explain the problem, relevant alternatives, the proposed decision, and its consequences.

**A proposal is not a requirement.** The current educational requirements live in [`spec/`](../spec/README.md). An accepted RFC records a decision; normative changes take effect only when the corresponding specification update is reviewed and merged.

## When to write an RFC

An RFC is required for a change that affects:

- Normative principles or other binding requirements in `spec/`.
- Required course metadata, assessment, structure, or completion conditions.
- The meaning or evidence requirements of course status labels.
- Conformance criteria or claims.
- Licensing, contributor obligations, or governance policy.
- The boundary between OEE's specification, curriculum, and implementations.
- Repository-wide structural decisions that change the standard's scope.

Routine corrections that preserve normative meaning can proceed directly through a pull request. If the distinction is unclear, raise the question in a public issue before changing a requirement.

## Write a self-contained proposal

Start from the [RFC template](TEMPLATE.md). A reader should be able to understand the proposal and its trade-offs without consulting internal architecture decisions, private planning documents, or implementation tickets.

A substantive proposal must cover the problem, affected people or systems, the recommended change, a credible alternative, impacts on courses and implementations, relevant conformance or evidence implications, migration considerations, and unresolved questions.

Include proposed wording when the wording is material to the decision. Refer to public specification documents for existing requirements, but explain the **new** decision fully in the RFC. Keep changing task ownership, progress updates, and release scheduling in public issue or pull-request discussions, not in the adopted technical contract.

## Decision lifecycle

| Status | Meaning |
| --- | --- |
| `draft` | Open for preparation or discussion; not approved |
| `accepted` | Approved for implementation under the recorded conditions |
| `rejected` | Declined, with a recorded reason |
| `withdrawn` | Withdrawn by the proposer |

The process follows [Governance](../GOVERNANCE.md):

1. Describe the problem and draft an RFC using the template.
2. Discuss the proposal publicly and revise it in response to substantive feedback.
3. Record the steward's acceptance, rejection, or request for revision.
4. For an accepted change, submit a separate implementation PR updating the affected authoritative documents and validation.
5. Record the implementation outcome or any unresolved work without rewriting the historical rationale.

The decision record should identify the decision-maker, date, reasons, significant alternatives or objections, conditions, and adopted implementation when applicable. Discussion alone is not approval.

## RFC index

| RFC | Decision | Implementation |
| --- | --- | --- |
| [0001 — Outcome-driven curriculum and proportionate assessment](0001-outcome-driven-curriculum.md) | Accepted, 2026-11-07 | [Specification `v0.2.0`, PR #34](https://github.com/0xbuffdev/open-engineering-education/pull/34); all five catalogs now use the current format |
| [0002 — Public Toolkit stewardship, scope, and licensing](0002-toolkit-stewardship-and-licensing.md) | Accepted, 2026-11-15 | [Steward decision, PR #63](https://github.com/0xbuffdev/open-engineering-education/pull/63); [Toolkit `0.1.0` published](https://github.com/0xbuffdev/open-engineering-education/releases/tag/toolkit-v0.1.0) after separate distribution review |
| [0003 — SEF academic progression and mathematical readiness](0003-sef-academic-progression.md) | Accepted, 2026-11-16; course changes merged | [SEF course updates, PR #83](https://github.com/0xbuffdev/open-engineering-education/pull/83) through [PR #101](https://github.com/0xbuffdev/open-engineering-education/pull/101); [current SEF catalog](../curriculum/SEF/README.md). Learner validation remains separate. |
| [0004 — Current-only OEE course sources](0004-current-only-course-sources.md) | Accepted, 2026-11-19 | [Current source and conformance requirements, PR #250](https://github.com/0xbuffdev/open-engineering-education/pull/250) (merged) |
| [0005 — Immutable curriculum releases without consumer Git revisions](0005-immutable-curriculum-releases.md) | Accepted for implementation design, 2026-11-20; original RFC did not authorize publication | [Toolkit `0.1.0`](https://github.com/0xbuffdev/open-engineering-education/releases/tag/toolkit-v0.1.0) and signed [curriculum `2026.11.1`](https://github.com/0xbuffdev/open-engineering-education/releases/tag/curriculum-2026.11.1) published after separate approvals; [Workspace `v0.1.0`](https://github.com/0xbuffdev/oee-workspace/releases/tag/v0.1.0) consumes them. [Release record](../tooling/RELEASE-DECISION.md) |
| [0006 — Foundational formal and computational reasoning in SEF](0006-sef-formal-computational-reasoning.md) | Accepted, 2026-12-01 | [SEF course-contract implementation, PR #295](https://github.com/0xbuffdev/open-engineering-education/pull/295) merged; independent review and learner validation remain separate |
| [0007 — Foundational programming language literacy in SEF](0007-sef-foundational-language-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/296#issuecomment-7313891255)) | [SEF2 course-contract implementation, PR #297](https://github.com/0xbuffdev/open-engineering-education/pull/297) merged; follow-up validation repairs and independent learner review remain separate |
| [0008 — Foundational machine execution and memory literacy in SEF](0008-sef-machine-memory-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/299#issuecomment-7314680017)) | [SEF6/SEF7 course-contract implementation, PR #300](https://github.com/0xbuffdev/open-engineering-education/pull/300) merged; follow-up validation and independent learner review remain separate |
| [0009 — Shared security foundations in SEF](0009-sef-shared-security-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/302#issuecomment-7315340816)) | [SEF9 course-contract implementation, PR #303](https://github.com/0xbuffdev/open-engineering-education/pull/303) merged; independent review and learner validation remain separate |
| [0010 — Shared concurrency literacy in SEF](0010-sef-shared-concurrency-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/304#issuecomment-7315839214)) | [SEF7 course-contract implementation, PR #305](https://github.com/0xbuffdev/open-engineering-education/pull/305) merged; full hosted validation and independent learner review remain separate |
| [0011 — Common network literacy in SEF](0011-sef-common-network-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/306#issuecomment-7316161652)) | [SEF7 course-contract implementation, PR #307](https://github.com/0xbuffdev/open-engineering-education/pull/307) merged; current-curriculum and six other checks passed, Toolkit/consumer and independent learner review remain separate |
| [0012 — Practical engineering quality and transfer in SEF](0012-sef-practical-engineering-quality.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/308#issuecomment-7316548153)) | [SEF course-contract implementation, PR #309](https://github.com/0xbuffdev/open-engineering-education/pull/309) merged; applicable Toolkit/consumer and independent learner review remain separate |
| [0013 — Professional process, estimation and resource reasoning in SEF](0013-sef-professional-process-resource-reasoning.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/310#issuecomment-7317046596)) | [SEF course-contract implementation, PR #311](https://github.com/0xbuffdev/open-engineering-education/pull/311) merged; full applicable hosted validation and independent learner review remain separate |
| [0014 — Common AI literacy in SEF](0014-sef-common-ai-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/312#issuecomment-7317361036)) | [SEF course-contract implementation, PR #313](https://github.com/0xbuffdev/open-engineering-education/pull/313) merged; full applicable hosted validation and independent learner review remain separate |
| [0015 — Computing history and societal context in SEF](0015-sef-computing-historical-societal-context.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/314#issuecomment-7317646977)) | [SEF course-contract implementation, PR #315](https://github.com/0xbuffdev/open-engineering-education/pull/315) merged; applicable Toolkit/consumer and independent learner review remain separate |
| [0016 — Common data modeling and management literacy in SEF](0016-sef-common-data-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/316#issuecomment-7317984360)) | [SEF course-contract implementation, PR #317](https://github.com/0xbuffdev/open-engineering-education/pull/317) merged; full hosted validation and independent learner review remain separate |
| [0017 — Versioned standards and evidence literacy in SEF](0017-sef-standards-evidence-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/318#issuecomment-7319215987)) | [SEF course-contract implementation, PR #319](https://github.com/0xbuffdev/open-engineering-education/pull/319) merged; hosted validation and independent learner review remain separate |
| [0018 — Common human-centered engineering literacy in SEF](0018-sef-human-centered-engineering-literacy.md) | Accepted, 2026-12-01 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/321#issuecomment-7321405101)) | [SEF course-contract implementation, PR #322](https://github.com/0xbuffdev/open-engineering-education/pull/322) merged; [regression correction, PR #323](https://github.com/0xbuffdev/open-engineering-education/pull/323) merged; independent learner review remains separate |
| [0019 — Application capability selection and lifecycle decisions](0019-app-capability-lifecycle-decisions.md) | Accepted, 2026-12-02 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/326#issuecomment-7338573166)) | [APP8 course-contract implementation, PR #327](https://github.com/0xbuffdev/open-engineering-education/pull/327) merged; independent learner review remains separate |
| [0020 — Comparative storage-model selection in APP4](0020-app-storage-model-selection.md) | Accepted, 2026-12-02 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/330#issuecomment-7338928152)) | [APP4 course-contract implementation, PR #331](https://github.com/0xbuffdev/open-engineering-education/pull/331) merged; applicable hosted and independent learner validation remain separate |
| [0021 — Comparative rendering architecture selection in APP20](0021-app-rendering-architecture-selection.md) | Accepted, 2026-12-02 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/332#issuecomment-7339351649)) | [APP20 course-contract implementation, PR #333](https://github.com/0xbuffdev/open-engineering-education/pull/333) merged; all reported post-merge workflows passed; independent learner validation remains separate |
| [0022 — Framework-neutral browser internationalization in APP2](0022-app-browser-internationalization.md) | Accepted, 2026-12-02 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/335#issuecomment-7340062939)) | [APP2 course-contract implementation, PR #336](https://github.com/0xbuffdev/open-engineering-education/pull/336) merged; applicable hosted and independent learner validation remain separate |
| [0023 — Bounded platform autoscaling in APP16](0023-app-platform-autoscaling.md) | Accepted, 2026-12-02 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/337#issuecomment-7340540312)) | [APP16 course-contract implementation, PR #338](https://github.com/0xbuffdev/open-engineering-education/pull/338) merged; applicable hosted and independent learner validation remain separate |
| [0024 — Network preparation and evolving delivery techniques in APP14](0024-app-edge-network-preparation.md) | Accepted, 2026-12-02 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/339#issuecomment-7341385120)) | [APP14 course-contract implementation, PR #340](https://github.com/0xbuffdev/open-engineering-education/pull/340) merged; applicable hosted and independent learner validation remain separate |
| [0025 — Static and dynamic linking competence in SYS1](0025-sys-linking-depth.md) | Accepted, 2026-12-03 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/344#issuecomment-7365966050)) | [SYS1 course-contract implementation, PR #345](https://github.com/0xbuffdev/open-engineering-education/pull/345) merged; applicable hosted and independent learner validation remain separate |
| [0026 — Service network diagnosis in SYS4](0026-sys-network-diagnosis.md) | Accepted, 2026-12-03 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/346#issuecomment-7366226547)) | [SYS4 course-contract implementation, PR #347](https://github.com/0xbuffdev/open-engineering-education/pull/347) merged; applicable hosted and independent learner validation remain separate |
| [0027 — Evidence-based delivery-model and capacity decisions in SYS8](0027-sys-delivery-capacity.md) | Accepted, 2026-12-03 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/348#issuecomment-7366464903)) | [SYS8 course-contract implementation, PR #349](https://github.com/0xbuffdev/open-engineering-education/pull/349) merged; applicable hosted and independent learner validation remain separate |
| [0028 — Executable bounded search competence in AI3](0028-ai-bounded-search-implementation.md) | Accepted, 2026-12-03 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/354#issuecomment-7375769682)) | [AI3 course-contract implementation, PR #355](https://github.com/0xbuffdev/open-engineering-education/pull/355) merged; all reported post-merge workflows passed; independent learner validation remains separate |
| [0029 — Bounded data-mining evidence in AI1](0029-ai-bounded-data-mining.md) | Accepted, 2026-12-03 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/356#issuecomment-7376517344)) | [AI1 course-contract implementation, PR #357](https://github.com/0xbuffdev/open-engineering-education/pull/357) merged; all reported post-merge workflows passed; independent learner validation remains separate |
| [0030 — Assistance profiles and learner ownership](0030-assistance-and-learner-ownership.md) | Accepted, 2026-12-05 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/373#issuecomment-7427703710)) | [Normative implementation, PR #374](https://github.com/0xbuffdev/open-engineering-education/pull/374); effective only after reviewed merge |
| [0031 — Accessibility and equivalent assessment routes](0031-accessibility-and-equivalent-assessment.md) | Accepted, 2026-12-05 ([decision](https://github.com/0xbuffdev/open-engineering-education/pull/376#issuecomment-7432496452)) | [Normative implementation, PR #377](https://github.com/0xbuffdev/open-engineering-education/pull/377), effective upon reviewed merge |
