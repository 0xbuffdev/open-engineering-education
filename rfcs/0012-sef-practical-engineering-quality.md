# RFC 0012 — Practical engineering quality and transfer in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #270](https://github.com/0xbuffdev/open-engineering-education/issues/270) (related maintenance scope; not approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Strengthen criterion-specific practical engineering evidence in SEF5 and SEF9 while retaining the existing SEF2 and SEF3 preparation and SEF10 cumulative transfer. Teach and assess risk-based testing, the limits of coverage, maintenance of an unfamiliar dependency including deprecation, and configuration and software lifecycle decisions. Reuse existing work and independent reviewers; no new course, module, assessment count, project, portfolio, live deployment or mandatory paid dependency.

## 2. Problem

At [reviewed source 4c3a1d82ec6d](https://github.com/0xbuffdev/open-engineering-education/tree/4c3a1d82ec6d01942a1271ab4f77a11ab276b5c8), the existing contracts establish the following evidence:

| Owner | Established evidence | Remaining gap or boundary |
| --- | --- | --- |
| [SEF2](../curriculum/SEF/SEF2.md), AS5 and AS7 | Learner-authored CLI, domain interfaces, validation, unfamiliar input | Retain; no separate maintenance portfolio |
| [SEF3](../curriculum/SEF/SEF3.md), O8/O11/O14 and existing assessments | Unfamiliar shell/environment diagnosis, portability and controlled configuration | Retain as preparation; do not duplicate shell mechanisms |
| [SEF5](../curriculum/SEF/SEF5.md), O3/O4/O12/O14/O15, AS2/AS4/AS6/AS7 | Independent unit/subprocess evidence, seeded defects, change impact, compatibility and accessible quality review | No explicit risk-to-coverage gap analysis or deprecation migration; AS7 permits explaining rather than making the unfamiliar revision |
| [SEF9](../curriculum/SEF/SEF9.md), O1–O5/O14–O16, AS9/AS11/AS7 | Traceable requirements, decisions, independent feature delivery, permissions and review | No explicit configuration precedence/environment distinction or software support/update/rollback/retirement evidence |
| [SEF10](../curriculum/SEF/SEF10.md), O7–O10, AS3/AS4 | Unaided scoped change, independent defense, ten-course transfer index, authentic prerequisite evidence and release/hold decision | Retain; do not add another transfer assessment or force artificial capstone functionality |

The [Design Guide](../curriculum/DESIGN-GUIDE.md) directs authors to derive competency and evidence before determining counts, preserve meaningful existing outcomes and avoid redundant submission. The gaps above are source-contract observations, not measured learner failures. The additional verification makes existing SEF5 capabilities more explicit; lifecycle/configuration competence in SEF9 is sufficiently distinct to merit a stable new outcome.

## 3. Proposed change

### 3.1 SEF5 — Risk-based verification and unfamiliar maintenance

Retain all fifteen outcome statements. O3/O4/O12 already own test design and causal repair; O14/O15 own compatibility, change impact and quality evaluation. Strengthen the corresponding evidence rather than inventing additional outcomes with the same meaning.

In existing Module 2 add one focused lesson on risk-based test selection and coverage limits: distinguish executed statements, decision/branch cases, requirements and risk coverage; derive a small risk-ranked matrix of promised behavior, severity and independent oracle, record exercised and unexercised cases, and demonstrate a seeded defect surviving a deliberately incomplete suite but failing a meaningful added test. Numeric line or branch instrumentation may be used if genuinely supported; otherwise use a transparent source decision/case table. A manually reasoned case table is not an instrumented coverage percentage. No fixed percentage, required external tool or general correctness guarantee.

Replace `SEF5-AS2` with successor `SEF5-AS8`. Preserve all previous Work, Criteria and Evidence and outcome mappings. Reuse the same defect/CLI fixture. Require a compact risk-to-test table containing normal, boundary and high-impact failure cases, distinguish why a passing but incomplete suite misses a supplied defect, then run a new independently derived test that rejects it and rerun the corrected suite. Record actual observed evidence, remaining untested cases and justified priorities, not a target test count. The existing AS4 determinism and repetition obligations remain unchanged.

In existing Module 3, prepare two distinct maintenance skills after interface/compatibility and characterization work:

- Trace an unfamiliar small local library or module through public documentation, call sites, dependency boundaries and independent characterization tests before making a narrow edit.
- Interpret an explicit deprecation notice/version contract, distinguish deprecation from immediate removal, compare supported replacement with justified temporary retention, verify the migration against valid/invalid behavior and the documented compatibility policy. Do not suppress a warning as the sole repair or require an online package registry.

Replace `SEF5-AS7` with successor `SEF5-AS9`. Preserve all prior obligations and mappings including the independent design-review and accessible evidence. Use the existing CLI and its dependency seam or a small reviewer-supplied, redistribution-permitted local dependency fixture. The reviewer supplies an unfamiliar bounded maintenance request and documented deprecated API with supported replacement; learner inspects actual call sites, predicts change impact, runs a baseline, makes and tests an actual focused change (not explanation alone), and shows that the supported interface and expected failure/side-effect behavior hold. Record the deprecation evidence, affected source, compatibility/transition decision, failing or diagnostic observation and verified correction. A single existing reviewer challenge can satisfy both the old change-impact requirement and the new maintenance requirement when the evidence supports both. No second standalone application. Keep AS6's handoff and update only its current reuse references to AS8.

### 3.2 SEF9 — Lifecycle and configuration decisions

Add `SEF9-O24`:

> Plan and verify a bounded software feature across development, verification, delivery, support, update, rollback and retirement; distinguish build-time and runtime configuration, justify environment-specific settings and precedence, and demonstrate a safe configuration change, invalid-setting failure and restoration with independently checked evidence.

In existing Module 2 add separate focused lessons on lifecycle planning and environment/configuration decisions. Distinguish intended development/test/delivery/support stages, ownership, version/change and stop criteria, rollback versus data restoration, and retirement of obsolete interfaces or artifacts. Distinguish build-time from runtime settings, documented defaults and precedence, non-sensitive environment differences, configuration versus secrets, and reproducible supported dependencies. Use disposable local settings and the existing feature plan, not actual cloud environments.

Expand existing Module 9 clean reproduction preparation to apply these decisions. Require `SEF9-AS12` as successor of AS7, retaining all previous Work, Criteria and Evidence and mappings and adding O24. Reuse existing stories, issue/decision history, versioned CSV feature, clean-start instructions and independent review. Map the feature lifecycle from request through verification, delivery/hold, ownership/support, update, rollback and retirement, with criteria, responsible role, dependencies and residual risk. Distinguish a modeled release/support/retirement step from an action actually executed. Identify build/run configuration for this CLI (an interpreted program may have no separate build step); record at least two safe local configuration/environment scenarios with explicit defaults, precedence where multiple sources exist, and non-sensitive settings. Independently predict outcomes, execute a normal and invalid-setting case with preserved existing data, restore the known-good configuration and rerun the relevant behavior. Use an existing supported CLI option or environment boundary, not a mandatory new configuration subsystem. Record actual commands, expected/observed results, configuration diff, redacted settings, cleanup/restoration and limitations, along with a reasoned update/rollback/retirement decision. No production credential, live deployment, mandatory cloud service or actual retirement of user data is required.

### 3.3 Preserve existing transfer boundaries

Do not change SEF2, SEF3 or SEF10. In particular, SEF10-AS3 already requires a verified unaided implementation or debugging challenge and AS4 already requires a ten-course revision-linked transfer index and an unfamiliar cross-course defense. Reuse the actual prerequisite evidence. Do not add a parallel portfolio, retest every earlier assessment in the capstone or introduce a GUI/cloud requirement.

## 4. Alternatives considered

| Alternative | Decision and rationale |
| --- | --- |
| Add another software quality course | Reject; existing owners and artifacts are adequate |
| Add a new standalone maintenance project or portfolio | Reject; focused unfamiliar dependency evidence can be integrated into the existing review |
| Require numeric coverage thresholds or a paid coverage tool | Reject; risk/behavior evidence is essential and percentage alone is not a competence measure |
| Expand the capstone | Reject; existing independent change and transfer contracts already cover the intended integration |
| Strengthen SEF5 AS2/AS7 and SEF9 AS7 within their existing modules | Preferred; explicit missing criteria with limited scope |

## 5. Impact assessment

SEF5 retains 15 outcomes, six modules and seven required assessments; SEF9 changes from 23 to 24 outcomes and retains nine modules and eight required assessments. Proposed preparation adds three focused SEF5 lessons (51 to 54), two SEF9 lessons (83 to 85), and enriches the existing SEF9 clean-reproduction lesson without a further lesson. These counts are consequences of distinct objectives, not design targets. Preserve all course prerequisites, prior outcomes and draft labels. Program outcome count would become 160, with 68 assessments unchanged, subject to source recount. No governance, licensing, course-format or release change.

## 6. Compatibility and transition

Record AS2 → AS8 and AS7 → AS9 in SEF5; AS7 → AS12 in SEF9. Reconcile current cross-references, including AS6 reuse ranges and later SEF9 artifact references, separately from full historical identifiers. Preserve earlier obligations and historical source/assessed evidence; previous decisions do not automatically establish the new criteria. Update catalog, course scope, mappings and regression checks without weakening RFC 0009 or earlier predecessor checks. No compatibility reader or consumer repin.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Coverage figures displace behavioral competence | Require independent oracles, defect rejection and limitations |
| Unfamiliar task assumes unavailable library or hidden grader | Small supplied, permitted local fixture, accessible documentation and disclosed criteria |
| Lifecycle planning turns into mandatory deployment | Local actual configuration evidence; clearly label modeled release/support/retirement actions |
| Extra work overloads existing assessments | Reuse existing fixtures and one reviewer challenge; measure incremental effort before readiness |
| Prior evidence is silently changed | Successor IDs, exact predecessor checks, revision-specific history and regression validation |

## 8. Validation plan

Preserve every predecessor outcome and assessment field, including AS6 references and previous RFC 0009 obligations. Recount source totals, inspect module preparation, current and historical references, and add positive and negative mapping/evidence regressions. Require full current-curriculum, SEF integrity, inventory, Markdown, links, DCO and applicable Toolkit/consumer checks before implementation merge.

Actual isolated Python standard-library probes were executed in disposable directories. A local deprecated API invoked with warnings treated as errors failed with DeprecationWarning; the supported replacement returned the independently expected output 6. Positive, zero and negative decision cases passed, and a mutation incorrectly accepting the negative case was rejected. A separate configuration fixture passed five independently specified cases: default, environment selection, CLI precedence, invalid value rejected with nonzero status, and restored default. A subsequent actual disposable Python probe reproduced the deprecated-interface diagnostic, replacement output 6, positive/zero/negative behavior, incomplete-suite acceptance of a seeded mutant and independent negative-test rejection. Five separate subprocess configuration cases returned expected outputs 4, 6, 8, nonzero status 2 for invalid input, and restored output 4. These prove bounded mechanism feasibility only; no instrumented coverage percentage, full unfamiliar learner task, real deployment, data rollback, independent review or measured workload is established.

Record actual learner and reviewer effort, accessible fixture availability and independent academic review before readiness decisions. Do not increase scope just to meet counts.

## 9. Open questions

Whether incremental SEF5/SEF9 work fits the existing pacing, how an independent reviewer supplies a genuinely unfamiliar accessible fixture, and which existing feature setting best demonstrates configuration without artificial functionality. These are validation questions, not authorization for another project or a mandatory third-party package.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/308#issuecomment-7316548153)
- **Rationale:** Strengthen existing quality criteria and establish distinct software lifecycle/configuration competence without duplicating capstone transfer.
- **Conditions:** Exact predecessor/reference reconciliation, separate reviewed implementation and full applicable hosted validation; independent review and actual learner/reviewer effort remain outstanding. No release, repin, status promotion or audit closure.
- **Implementation pull request:** pending
