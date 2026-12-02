# RFC 0022 — Framework-neutral browser internationalization in APP2

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-02
- **Last updated:** 2026-12-02
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Make bounded internationalization an explicit assessed capability in APP2.
Use one existing browser workflow and free standard browser APIs to
preserve domain meaning, user intent and accessible interaction across
representative locales. Keep the established accessibility, usability and
security audit intact; require neither professional translation nor a
separate multilingual application.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/49a32806584927b3408b0d237a8ded8868f93f10),
[APP2](../curriculum/APP/APP2.md) O12 covers localization, user feedback,
input methods and variable text length/direction. Module 11 lesson 5
already introduces Intl number/date formatting, RTL and motion.
AS4 requires a long/RTL/localized **or** reduced-motion journey,
not a reproducible multi-locale workflow with plural selection, message
boundaries, locale fallback and unchanged domain values. A learner can
satisfy the current audit without demonstrating those mechanisms.

[APP17](../curriculum/APP/APP17.md) owns semantic markup and responsive
CSS; APP18 and APP19 own language and typed foundations. APP2 owns
framework-neutral browser behavior. [APP20](../curriculum/APP/APP20.md)
applies these foundations to React and already stresses RTL/long text
through dynamic state. [APP14](../curriculum/APP/APP14.md) is elective
and investigates language/encoding representation and shared cache
correctness; [APP13](../curriculum/APP/APP13.md) addresses mobile
engineering. Neither is necessary to establish the common browser
competency. Do not require those electives or introduce new courses.

[ECMA-402](https://402.ecma-international.org/) defines internationalization
APIs for locale negotiation, numbers, dates and plural rules.
W3C guidance on [language declarations](https://www.w3.org/International/questions/qa-html-language-declarations.en)
and [right-to-left structural markup](https://www.w3.org/International/questions/qa-html-dir.en)
distinguishes language metadata from direction. Use these mechanisms
and the installed browser's actual supported locale data; do not infer
translation quality or universal output from one runtime.

## 3. Proposed change

### APP2 — explicit outcome

Retain O1–O14 unchanged. Add:

- **APP2-O15:** Implement and verify a bounded internationalized browser
  workflow using explicit locale selection and fallback, locale-sensitive
  number and date presentation, plural-aware messages, language and
  direction metadata and safe translation boundaries; preserve canonical
  domain values and accessible interaction across locale changes and
  diagnose representative localization failures.

Map O15 in Module 11 and AS7, the successor to AS4. Clarify the overview
that APP2 owns a small framework-neutral internationalization workflow,
not professional translation, international market compliance or a
full localization platform.

### Instructional preparation

Split the existing Module 11 lesson 5 because it currently combines
localization, bidirectionality and motion, and the new implementation
competency warrants a distinct worked investigation. Replace it with:

**Lesson 5 — Locale, messages and canonical domain values** — Use explicit
   locale preference and supported-locale fallback; format numbers,
   currency amounts with unchanged currency codes, dates with an explicit
   time-zone policy, and plural-aware complete messages through a small
   local catalog. Distinguish language, locale, currency and time zone;
   keep canonical typed values separate from display strings and explain
   why Intl formatting is not a general parser or translator.

**Lesson 6 — Language, direction and inclusive presentation** — Inspect HTML
   lang and dir, mixed-direction text isolation and logical layout,
   long labels and dynamic errors/status. Test keyboard/focus, input
   preservation and text reflow across locale changes, and retain
   reduced-motion/contrast preferences and understandable non-animated
   state changes from the predecessor lesson.

Renumber the remaining two lessons without changing their content.
No new module or course. The split separates data/message reasoning
from accessible presentation and makes practice manageable; it is
not an arbitrary lesson-count increase.

### Assessment contract

AS7 succeeds AS4 (dynamic accessibility, usability, internationalization
and browser security audit). Preserve all predecessor outcomes, Work,
Criteria and Evidence clauses and add O15.

**Work addition:** Reuse one existing synthetic form/list or booking
workflow with a numeric quantity, a fixed amount and explicit currency,
a date/time with defined domain meaning and at least one count-dependent
status or error message. Specify independent expected outcomes, including
unchanged typed values, identifiers, currency, timestamp or calendar
date, draft state and action result. Use a small bundled message catalog
for at least two supported locales, including one RTL locale with plural
behavior beyond English singular/other (for example en-GB and ar).
Use local, inspectable supplied or learner-authored message fixtures;
label unreviewed translations and synthetic text honestly. Test actual
supported locale resolution and a well-defined fallback for unsupported
preferences and missing message keys or variants. Avoid a paid translation
service, framework, locale-data download or remote dependency.

Format the same numeric and monetary values and date/time using
Intl.NumberFormat and Intl.DateTimeFormat with explicit locale, currency
and time-zone policy as appropriate. Preserve the difference between
a calendar date and an instant; do not shift a date-only domain value
by treating it as an arbitrary local instant. Do not convert currencies
merely because the locale changes. Use Intl.PluralRules (or documented
equivalent) with complete message templates and safe typed placeholder
substitution. Exercise at least 0, 1, 2 and a count that selects a
different applicable plural category; verify the selected categories
against the chosen locales and rounding policy. Do not assume every
language uses English plural rules or assemble sentences from translated
fragments. Keep untrusted names/identifiers as data, not HTML or message
keys. Formatting APIs are not general localized parsers; keep the existing
validated input contract, or explicitly implement and test any added
localized input policy.

Switch locales in the real local app without changing domain values,
losing a draft, resetting a relevant control or bypassing validation.
Set appropriate document and changed-language metadata, direction
and mixed-direction isolation (for example bdi or dir=auto where
appropriate); check long labels, mixed-script identifiers, error/status
announcements, native keyboard operation and focus. Reuse the original
AS4 reflow, resize and reduced-motion evidence. Inject an actual defect
such as a missing key, wrong plural branch, unsafe interpolated markup
or stale direction, show its impact, repair it and run regressions.
Record actual browser/runtime versions, resolved locales/options,
message-fixture provenance and observed limitations; do not claim
native-speaker evaluation when it did not occur.

**Criteria addition:** The same independently specified task succeeds
in both supported locales; number/currency/date presentation and
plural-aware complete messages follow the declared locale and domain
policies. Locale switching and fallback do not change canonical values,
currency, date semantics, identifiers, draft state or authorization.
Missing keys/variants have deterministic understandable behavior;
unsupported locale preferences do not crash the workflow. Safe
substitution cannot introduce executable markup; language and direction
metadata, mixed text, focus, keyboard interaction and status/error
behavior are verified. At least one localization defect has observable
before/after evidence and a regression. Exact formatting may differ by
runtime/locale-data version; evaluate documented semantics, not arbitrary
punctuation or whitespace snapshots. Translation accuracy beyond reviewed
fixtures and untested assistive environments remain qualified. All
preceding accessibility, usability and browser security criteria remain
mandatory.

**Evidence addition:** Extend the same audit record with versioned
catalog/fixture and locale/fallback policy, independent task and
invariant matrix, actual number/date/plural observations, locale-switch
and keyboard/focus/status traces, before/after defect and regression
evidence, resolved locale/options, and translation-provenance and
accessibility limitations. Reference the existing AS4 artifacts rather
than duplicate them. No additional summative submission.

Keep AS1–AS3 and AS5 unchanged. AS6 continues to integrate the accepted
app; update current AS4 references to AS7 without weakening any
existing AS6 criteria or requiring a duplicate localization experiment.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain current localized/RTL stress check | No extra effort | Formatting, plural rules and locale invariants remain optional | Reject for this gap |
| Teach internationalization only in React | Convenient framework integrations | Framework-dependent and too late for browser foundations | Reject |
| Require a full localization platform or professional translation | Broader operational experience | Unnecessary access and linguistic barriers | Reject |
| Extend APP2's existing audit | Bounded practical evidence with existing tools | Adds fixture and reviewer effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

APP2 retains 12 modules, six required assessments, core classification,
APP17 and APP19 prerequisites, draft status and 12–16 week duration.
The lesson split raises 67 lessons to 68, and O15 raises 14 outcomes
to 15. AS7 succeeds AS4. APP20, APP13, APP14 and the other programs
remain unchanged.

Estimated incremental effort: 1–2 focused hours for the small catalog,
formatting and locale change, 1–2 hours for testing and audit evidence,
and 15–30 minutes of reviewer time. These are unmeasured estimates.
Use the same task and existing AS4 tests, not a site-wide translation
exercise. Actual learner/reviewer calibration remains necessary.

### Implementations

The current course format suffices. On separately approved release,
update derived views and outcome/assessment identities. Standard
browser APIs and bundled local fixtures suffice; a supplied fixture
must work with declared supported locale data. No new provider or paid tool.

### Evidence and status labels

Prior evidence remains revision-bound. O15 requires direct evidence
at the successor revision. No claim of multilingual fluency, complete
translation coverage, international regulatory compliance or readiness
promotion follows from source changes.

### Conformance

No global conformance rule changes. Completion requires six current
assessment decisions, including the added O15 evidence in AS7.

### Licensing and governance

Use lawful synthetic or appropriately licensed message fixtures and
record provenance. No change to licensing or governance authority.

## 6. Compatibility and transition

AS7 materially succeeds AS4. Preserve all original outcomes and
assessment clauses; do not silently rename historical AS4 decisions.
Update the assessment summary, current completion declarations, Module
12 and AS6 references, and prior-evidence index to identify AS1–AS3,
AS7, AS5 and AS6 explicitly. Governed equivalence must establish O15
rather than merely rename an old result. No release, repin or status
promotion follows automatically.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Localized display corrupts domain data | High | Canonical typed values, explicit date/currency policy, independent invariants |
| English-only plural or message assembly | Material | Real supported plural categories, complete messages and fallback |
| Unsafe translated or interpolated HTML | High | Safe text rendering, trusted catalog keys and negative tests |
| Unverified translation claims | Material | Provenance labels, supplied fixtures and bounded review |
| Extra workload or hidden service | Material | One small local task, split existing lesson and reuse original evidence |
| Broken assessment identities | High | Explicit successor, historical record and regression checks |

## 8. Validation plan

After acceptance, compare exact O1–O14, original AS4 clauses and
unchanged AS1–AS3/AS5 against the reviewed source. Check O15 mapping,
lesson sequence, six current assessment identities and AS6 reference-only
changes. Verify metadata, core prerequisites and unaffected electives.
Add APP regression tests for nonconsecutive IDs, required locale
resolution, formatting, pluralization, fallback, direction, canonical
values, accessible interaction and preserved original security criteria.
Check isolated fixtures and RFC links.

Where feasible exercise a small local fixture with the pinned browser:
inspect Intl supported/resolved locales, plural categories, currency
and explicit time-zone/date handling, missing-key fallback, safe
substitution, lang/dir, locale switching and preserved domain data.
Report actual runtime/browser evidence separately from simulated
checks and do not equate them with learner assessment. Run applicable
current curriculum, APP, regression, inventory, Markdown, links,
boundary and Toolkit/consumer checks.

Independent academic review should challenge a changed locale or
ambiguous date/input requirement and evaluate whether the learner
preserves semantics. Actual learner workload, reviewer agreement and
accessible resource feasibility remain separate gates.

## 9. Open questions

Learner/reviewer effort, locale-data availability on supported devices
and linguistic review of supplied fixtures remain to be calibrated.
Full translation workflows, localization operations, region-specific
policy, advanced input and collation are not automatically core scope.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/335#issuecomment-7340062939))
- **Decision date:** 2026-12-02
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish bounded internationalization through a real local workflow while retaining framework-neutral foundations and the original accessibility/security audit.
- **Conditions:** Preserve existing outcomes, assessment obligations, core prerequisites and elective boundaries; independent learner/reviewer review remains separate. No release, repin or status promotion.
- **Implementation pull request:** Submitted separately; merge evidence pending.
