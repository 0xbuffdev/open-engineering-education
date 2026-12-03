# RFC 0029 — Bounded data-mining evidence in AI1

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-03
- **Last updated:** 2026-12-03
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Strengthen the existing AI1 exploratory data investigation with one
bounded, independently evaluated mining question: rule-based anomaly
screening or frequent-pattern discovery. Require honest observed
false-discovery or pattern-replication evidence, selection boundaries
and limitations. Neither new model training nor a separate project
is required.

## 2. Problem

At [reviewed source d979c97](https://github.com/0xbuffdev/open-engineering-education/tree/d979c97fe8bc6697a56b72b37c62579abe12dd20),
[AI1](../curriculum/AI/AI1.md) O6 and Module 5 distinguish malformed
records from valid extremes; AS3 assesses two descriptive comparisons,
denominators, missingness, uncertainty and accessible reporting.
AS4 establishes partition design without training a model. None
requires executing a discovery or screening rule and testing whether
the selected cases/patterns have independently supported meaning.
Removing inconvenient outliers is not an anomaly-detection assessment;
a descriptive association is not a validated frequent-pattern rule.

[AI4](../curriculum/AI/AI4.md) O8/O13 and AS5 preserve fit/selection
boundaries; O14/O15 and AS6 already assess class imbalance, confusion
metrics, threshold policies and held-out error analysis; O18 and AS7
assess clustering and PCA. These are not equivalent to all data-mining
methods. AI5 owns actual neural representation learning, AI7 owns
text ranking and extraction/classification, AI9 owns generative
model mechanisms, AI10 owns adaptation, and AI13 owns system
evaluation and rare-failure evidence. Do not duplicate their model
or evaluation contracts in AI1, or credit their later assessments
as earlier readiness.

A bounded data-mining investigation is warranted in the existing
scientific-data scope: learners must distinguish a discovered candidate
from independent confirmation before using patterns or screening
decisions as subsequent evidence. A rule over lawful, verified records
can demonstrate this distinction without fitting a predictive model.
Full unsupervised anomaly-model comparison, association-rule algorithm
engineering, text mining and production analytical pipelines remain
specialist questions; no new course or prerequisite is justified.

## 3. Proposed change

### Learning outcome and teaching

Add **AI1-O14:** Execute and independently evaluate a bounded
data-mining investigation, separating candidate discovery from
confirmation, reporting false alerts or unreplicated patterns and
their denominators, and defending the effects of selection,
missingness, representativeness and resource limitations.

Map O14 to Module 6 and the integrated Module 9. Add one focused
lesson in Module 6 after distribution and grouping, entitled
**Discovery rules and independent confirmation**. Teach the
difference between valid extremes and suspicious cases, observation
units, a prespecified screening threshold or candidate rule family,
appropriate independent references, held-out checks, support and
confidence where relevant, false-alert/replication denominators
and selection sensitivity. Work through one of the reference
investigations below; the other illustrates an alternative method,
not a second compulsory investigation. Connect the rule-selection
boundary to existing Module 7 partition instruction; no new module
or model-fitting requirement.

### Assessment successor

Replace AI1-AS3 with AI1-AS6, retaining O7/O8/O9 and every existing
descriptive comparison, communication, uncertainty, independent
calculation, accessibility and missingness/selection obligation.
Add O14. Preserve AS1/AS2/AS4/AS5 and their existing requirements.
Update the current outcome mapping and references and retain
historical AS3 decisions at the actual assessed revision.

**Work addition:** In the same verified dataset investigation,
or a small related synthetic generator, execute one of the two
bounded methods below, or an independently reviewable equivalent
of the selected method. A genuine mining comparison may count as
one of the two existing descriptive comparisons only if it also
satisfies all the original comparison criteria.

Declare the observation unit, candidate population, stable source
identities, known independent labels or independently enumerated
pattern memberships, candidate rule/threshold, discovery or
calibration records, separate confirmation records and metric
definitions before opening confirmation results. Freeze the rule
and success policy; where no fitting is used, state how the
predeclared rule was chosen. Apply deterministic local source,
compare predicted and observed results against an independent
calculation, and disclose coverage, error or nonreplication and
zero-denominator behavior. Run one changed missingness, selection
or group-composition case; label the result as sensitivity analysis,
not a fresh independent test. Report actual input/candidate counts,
a bounded resource observation or justified operation count, and
uncertainty/representativeness limitations. Do not tune on the
confirmation results and report them as untouched evidence.

For anomaly screening, compare an explicit simple alert rule with
a no-alert baseline using independent outcome labels; distinguish
valid extreme values from independently established anomalies.
For pattern discovery, compare candidate support/confidence on
discovery and confirmation records with a predeclared minimum
support/confidence policy and a no-rule baseline (no discoveries
claimed). A candidate not replicated on this small confirmation
sample is not thereby proven false in the population.

### Reference A — rule-based anomaly screening

Use synthetic independent event IDs a–h, one score available at
screening time, and an independently stipulated later binary
outcome. The outcome is not generated from the screening rule;
it is unavailable to screening and used only for evaluation.
Fix the threshold at score at least 8 before these evaluation
rows are opened. The score is a toy measurement, not a probability.

| Event | Score | Independent outcome |
| --- | ---: | ---: |
| a | 9 | 1 |
| b | 8 | 0 |
| c | 7 | 1 |
| d | 2 | 0 |
| e | 1 | 0 |
| f | 6 | 0 |
| g | 3 | 0 |
| h | missing | 1 |

Flag a and b, do not flag c–g, and report h separately as unscored,
not as a known negative. Coverage is 7/8. Among seven scored
events, TP=1, FP=1, FN=1, TN=4. Precision is 1/2, recall is 1/2
among scored positives, false-positive rate is 1/5 among scored
negatives, and observed false-discovery proportion is 1/2 among
alerts. Across all three independently positive events, only one
was detected; report the unscored positive explicitly rather than
claiming full-population recall of 1/2. The no-alert baseline
on the same scored records has TP=0, FP=0, FN=2, TN=5, recall 0
and undefined precision/false-discovery proportion. It does not
silently pass the unscored record.

For a sensitivity check at threshold 10 on the same records, there
are no alerts and the scored confusion counts equal the no-alert
baseline. Label this a changed-policy diagnostic, not an independent
confirmation or basis for choosing the final threshold. The
independently labeled false alert and missed event illustrate why
outlier size is not ground truth. For a separate missingness sensitivity case, make b's score
unavailable while retaining its independent outcome. Coverage becomes
6/8, with TP=1, FP=0, FN=1, TN=4 among scored rows, and b and h
unscored. The observed alert precision rises to 1 although the rule
and detected positive do not change; disclose the lost negative
coverage. The sample is synthetic and small; observed false-discovery
proportion is not a statistical false-discovery-rate guarantee.

### Reference B — frequent-pattern discovery

Use four discovery baskets with distinct IDs D1–D4 containing
{A,B}, {A,B}, {C}, {C}; and four separate confirmation baskets
E1–E4 containing {A,B}, {A}, {A}, {B}. A basket is the observation
unit; each item occurs at most once within a basket. All baskets
are complete under the stated source contract. Predeclare the
two candidate rules A implies B and B implies A, minimum joint
support 1/4 and minimum confidence 1/2, inclusive.

Support is the fraction of eligible baskets containing both items.
Confidence is the fraction of eligible antecedent-containing
baskets also containing the consequent. Enumerate both membership
sets independently; confidence is undefined when the antecedent
count is zero. No valid basket denominator also means support is
undefined.

Discovery: both rules have joint support 2/4 and confidence 2/2.
Confirmation: both have support 1/4. A implies B has confidence
1/3 and does not meet the frozen criterion; B implies A has
confidence 1/2 and meets it. One of two selected rules fails to
replicate under the stated finite-sample rule. The no-rule baseline
makes no discoveries; a nonreplication fraction with zero selected
rules is undefined, not zero.

If one of the A-only confirmation baskets is unavailable, do not
silently replace it with an empty basket. Under an explicitly
qualified complete-case sensitivity analysis, support becomes
1/3 for both rules and confidence becomes 1/2 for both. The
observed nonreplication fraction changes from 1/2 to 0/2; the
original confirmation decision remains recorded. Explain why
missingness can make a rule look better. If the missing contents
are unknown, do not claim the complete-case result for the original
population. Observed nonreplication is not proof of a false
population association, nor an estimate of formal statistical FDR.
An association rule is not a causal implication.

### Criteria and evidence addition

The selected method executes reproducibly with independently
checked labels or membership counts, correct inclusion and
denominator conventions, frozen discovery/confirmation policy,
actual candidate/results and baseline, a changed-case diagnostic,
and a justified interpretation. Reference A's original screening
and no-alert counts, unscored positive, precision, recall and
false-discovery proportion must agree when that fixture is used;
reference B's directional confidence, support, selected rule
count and confirmation/nonreplication results must agree when
that fixture is used. Equivalent cases must expose comparable
false-alert or nonreplication behavior, explicit zero denominators
and independent ground truth or count oracles. Do not award full
anomaly-model or data-mining competence from descriptive plots,
arbitrary thresholds, unverified membership, attractive patterns
or automatic source-code output.

Supply versioned lawful fixtures or generator, frozen rule
configuration and source/partition IDs, executable analysis and
reproduction commands, independent counts/expected results,
baseline and normal/negative/sensitivity outputs, input/candidate
counts and resource limits, accessible report and attributable
reviewer explanation. Retain all prior AS3 evidence. Do not require
a separate project, model-training run or all mining methods.

## 4. Alternatives considered

| Alternative | Benefit | Limitation | Decision |
| --- | --- | --- | --- |
| Retain descriptive-only analysis | No additional effort | No independent discovery/confirmation evidence | Reject |
| Require both methods and train anomaly models in AI1 | Wider exposure | Duplicates later ML work and expands the prerequisite scope | Reject |
| One bounded rule-based investigation in AI1 | Directly tests discovery and confirmation; reuses data | Requires incremental learner and reviewer effort | Prefer |
| Add an advanced mining course to the core | Specialist depth | No established general graduation need | Do not adopt |

## 5. Impact assessment

AI1 grows from thirteen to fourteen outcomes and from 61 to 62
lessons, with nine modules, five required assessments, SEF10
entry, draft status and provisional 14–18-week duration retained.
AS6 succeeds AS3 rather than adding another assessment. AI4 and
later course prerequisites and required outcomes remain unchanged.
Existing AI1 data-quality, partition, reproducibility and reporting
contracts are retained. Learners can use ordinary Python or
equivalent CPU-local tooling; no paid service, private dataset,
GPU or external API.

The one added lesson follows a distinct assessed competency;
the lesson count is not a design target. Actual incremental
practice, debugging and assessment time remain unmeasured.
No new course, program, model-training requirement, schema change
or broader specialist certification is introduced.

## 6. Compatibility and transition

The material successor AS6 requires separate revision-specific
evidence. An AS3 pass remains a historical decision under its
original contract and is not automatic evidence of O14. Governed
equivalence must independently establish the successor clauses.
Update current completion count, mappings, module links and
revision history. Do not rewrite historical results.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| False alerts treated as invalid data | Independent labels and explicit unscored state |
| Discovery/test leakage | Frozen thresholds, rule family and separate confirmation |
| Small-sample claims of statistical FDR or causality | Report observed fractions and qualified limitations |
| Unnecessary breadth or duplicated ML work | Select one method; reuse existing local evidence |
| Unmeasured workload | Measure incremental effort with actual learners/reviewers |

## 8. Validation plan

Independent Python standard-library enumeration reproduced reference
A's TP1/FP1/FN1/TN4 with one unscored event, and zero-alert TP0/FP0/
FN2/TN5 with one unscored event. Reference B's discovery support
1/2 and confidence 1 for both rules, confirmation support 1/4
and confidence 1/3 and 1/2, and changed-case support 1/3 and
confidence 1/2 for both were independently checked using exact
fractions. These are finite reference calculations, not actual
learner evidence or population results.

Record steward decision before a separate implementation PR.
Compare the proposed source to the reviewed baseline, verify
all original assessment criteria, mappings, counts, metadata
and revision history. Replay both reference cases, zero
denominators and changed-case behavior; run applicable curriculum
inventory, source-pinned export, installed-consumer, Markdown,
links and public boundary checks. Independently measure actual
incremental learner/reviewer effort before claiming feasibility.

## 9. Open questions

Independent academic acceptance, resource and workload calibration,
and advanced anomaly-model, large-scale pattern-mining and DATA/AI
specialist pathway scope remain open. No coverage equivalence
or learner result is inferred from the illustrative cases.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/356#issuecomment-7376517344))
- **Decision date:** 2026-12-03
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish independent discovery and confirmation evidence within AI1's existing dataset investigation, without duplicating model-training competence.
- **Conditions:** Preserve original outcomes and assessment requirements, one selected mining method, five assessments, nine modules, SEF10 entry and accessible local evidence. Independent academic and workload validation remain separate. No release, repin or readiness promotion.
- **Implementation pull request:** [#357](https://github.com/0xbuffdev/open-engineering-education/pull/357) merged at `a23ebfad38a3dc454e7c67ebeb17eca29cdbf972`. All eight reported post-merge workflows passed; independent academic and learner validation remain separate.
