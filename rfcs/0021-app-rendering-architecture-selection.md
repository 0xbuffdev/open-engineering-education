# RFC 0021 — Comparative rendering architecture selection in APP20

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-02
- **Last updated:** 2026-12-02
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Make rendering and delivery selection an explicit, assessed APP20 capability.
Compare build-time static HTML, client-side rendering and request-time server
rendering using a small local fixture; investigate hydration separately from
where and when HTML is produced. Retain the actual React application and
existing measured optimization work. Do not require a full-stack framework,
production backend or APP10 elective.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/82ce10b97bdad1b47d26930318653fa117b2aeb8),
[APP20](../curriculum/APP/APP20.md) O15, Module 1 lesson 4, Module 12 lesson 6
and AS5 already address client/server rendering and hydration conceptually.
AS5 also requires actual measured optimization of a React application.
However, a learner can satisfy its rendering-alternative requirement by
explaining terminology without comparing initial HTML, availability of
interaction, transfer cost, freshness or failure behavior for the same task.
The real profiling work need not compare delivery architectures.

[APP1](../curriculum/APP/APP1.md), [APP17](../curriculum/APP/APP17.md) and
[APP2](../curriculum/APP/APP2.md) own Web, semantic HTML and browser mechanisms.
[APP10](../curriculum/APP/APP10.md) O5 and Module 4 investigate advanced
delivery and hydration costs; its elective evidence cannot establish core
completion. APP5 owns actual integrated frontend/backend/data work.
This is a bounded selection gap, not an absence of rendering instruction.

[Rendering on the web](https://web.dev/articles/rendering-on-the-web)
describes delivery trade-offs. React's
[client APIs](https://react.dev/reference/react-dom/client),
[server APIs](https://react.dev/reference/react-dom/server) and
[static APIs](https://react.dev/reference/react-dom/static) distinguish
client rendering, HTML generation and attaching React to existing HTML.
The [noninteractive markup API](https://react.dev/reference/react-dom/server/renderToStaticMarkup)
does not produce a hydratable React root. Use documentation for the pinned
release and actual observations, not claims that one strategy is always faster.

## 3. Proposed change

### APP20 — explicit learning outcome

Retain O1–O16 exactly. Add:

- **APP20-O17:** Compare build-time static, client-side and request-time
  server rendering for the same bounded user task; investigate hydration,
  initial content and usable interaction under controlled local conditions,
  assess freshness, caching, accessibility, privacy, failure and operating
  trade-offs, and justify a delivery choice using observed evidence and
  explicitly bounded assumptions.

Map O17 in Modules 1 and 12 and in AS7, the successor to AS5. Preserve the
client-only reference application's implementation and all existing learning
outcomes, including measured React optimization. Clarify the overview that
local comparative experiments do not constitute production SSR proficiency.

### Instructional preparation

Retain the existing module and lesson counts. Refine Module 1 lesson 4
to distinguish HTML generation time, delivery/cache policy and client
activation as separate decisions. Include static content with native
navigation, a client-rendered shell, and build-time or request-time React
HTML with hydration; distinguish React Server Components from SSR and
hydration without requiring their implementation.

Extend Module 12 lesson 6's existing trade-off defense with a worked
comparison using the small fixture below. Reuse the lesson's recorded
browser/build conditions and correctness checks. Keep the original
optimization verification; avoid a separate application or specialist
performance laboratory. If learner review finds the lesson congested,
split it in a later reviewed source change rather than remove a capability.

### Assessment contract

AS7 succeeds AS5 (React feature architecture, performance and rendering
architecture decision). Preserve every original AS5 outcome and Work,
Criteria and Evidence obligation. Add O17.

**Work addition:** Reuse one public synthetic view from the evolving app,
with the same initial data, semantic content, native navigation and one
small React-dependent action. Define expected content, navigation, action
result and failure behavior before comparing variants. Use the existing
pinned React/build/browser toolchain and a small local fixture (supplied or
learner-authored); a minimal request-time adapter may use the existing
developer-tool runtime. No APP21/APP3 prerequisite, new server framework,
production service, paid account or new app is required.

Compare three reproducible variants of that view:

- Build-time generated static HTML, with matching client hydration if the
  React action is required. Inspect a native-link-only/no-script baseline
  to distinguish content delivery from activation.
- Client-rendered shell, with the view produced in the browser.
- Request-time generated HTML from the same React view, with matching
  client hydration. Distinguish actual request-time generation from
  merely serving a previously generated file.

Use a compatible hydratable HTML API for the hydrated variants. Compare
initial HTTP HTML (before scripts), bytes transferred for HTML/JavaScript,
and time to visible task content and verified usable interaction, under
the same declared browser, build, fixture and cold-cache/network settings.
Record at least three comparable runs per variant, variation and any
measurement limits; a user-visible action with an independent expected
result establishes usability, not an arbitrary timer or event alone.
Repeat a relevant case with script disabled or delayed; introduce and
diagnose a deliberate server/client initial-data mismatch in a hydrated
variant, then restore matching initial state and verify the action.
Check semantic content, keyboard navigation and focus, and label unsupported
actions rather than silently count a noninteractive static page as equivalent.

For a public view and a hypothetical identity-scoped/freshness requirement,
explain when build output becomes stale, when request generation helps,
where authoritative data and authorization belong, and why private HTML
or serialized state must not be shared via a public cache. Do not use real
private data. Compare network/CPU assumptions, client bundle costs,
request-time work, cache invalidation, failure recovery and maintenance.
Defend one appropriate choice; the existing client-only design may remain
the best fit. Streaming, partial hydration, RSC, edge rendering and
framework-specific optimizations are optional documented alternatives,
not required implementations.

**Criteria addition:** All three variants represent the same independently
specified task and data. The learner distinguishes generation time from
hydration and visible content from usable interaction, identifies the
observed mismatch and correction, and verifies at least one script-failure
or delayed-activation case. Comparison uses actual local artifacts,
observations and reproducible conditions, not generic framework claims.
The choice accounts for cache/freshness, authorization and private data,
accessibility, failure and operating assumptions. A justified client-only
choice can pass. Do not infer production latency, SEO, server capacity or
global performance from local samples. All original measured optimization,
correctness, accessibility and recovery requirements remain mandatory.

**Evidence addition:** Extend the existing architectural reflection with
the small fixture/source or reproducible commands, independent expected
results, initial response and network evidence, repeated measurements
with environment and variation, task/keyboard observations, mismatch
before/after evidence, cache/privacy/freshness reasoning and justified
choice. Link existing profiler and regression evidence rather than copy
it. Distinguish observed behavior, documented guarantees, hypotheses and
unexecuted alternatives. No additional summative submission.

AS1–AS4 remain unchanged. AS6 continues to integrate the accepted project;
only current references to AS5 change to AS7, including its evidence index.
AS6 need not repeat the delivery experiment.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain conceptual explanation only | No extra workload | Comparative evidence is not required | Reject for this gap |
| Require a production SSR framework | Deeper integration experience | Hidden prerequisites, extra deployment and specialist scope | Reject |
| Leave the comparison exclusively in APP10 | Strong advanced performance depth | Elective cannot establish core capability | Reject as sole owner |
| Compare one local view inside AS5 | Direct evidence and bounded reuse | Adds a small experiment and reviewer effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

APP20 retains thirteen modules, 76 lessons, six required assessments,
its existing prerequisites, core classification, draft status and
12–16 week duration. Outcomes increase from sixteen to seventeen.
AS7 succeeds AS5. APP10 and all other courses remain unchanged.

Estimated incremental effort: 1–2 focused hours to prepare/run the small
fixture and 1–2 hours to interpret/document the evidence, with 15–30
minutes of reviewer effort. These are unmeasured estimates. Use one view,
three small variants and the existing assessment record; no separate
deployment. Actual learner and reviewer calibration remains necessary.

### Implementations

The current course format suffices. On a separately approved release,
update derived views, assessment identity and outcome mappings. Use the
existing free local browser and React/tooling dependencies. A minimal
reproducible local fixture must be feasible with the declared release;
no required external service or framework.

### Evidence and status labels

Existing historical evidence remains revision-bound. O17 requires direct
evidence at the successor revision. No learner achievement, production
SSR mastery or readiness promotion follows from source changes.

### Conformance

No global conformance rule changes. Completion requires all six current
assessment decisions and coverage of O17 through AS7.

### Licensing and governance

No changes. Use synthetic data and freely available tooling and references.

## 6. Compatibility and transition

AS7 materially succeeds AS5. Preserve historical AS5 evidence and every
original clause; do not silently rename prior decisions. Update the
assessment table, required assessment declaration, Module 13, AS6 Work,
Criteria and Evidence references, and final completion wording to name
AS1–AS4, AS7 and AS6 explicitly, without misleading contiguous ranges.
Governed equivalence must establish the additional competency. No release,
repin or status change follows automatically.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Visible content mistaken for interaction | High | Independent action result, delayed/disabled script and hydration checks |
| Incomparable local measurements | Material | Same view, data and conditions, repetitions and explicit limitations |
| Private HTML or state cached publicly | High | Synthetic identity scenario, explicit authorization and cache boundaries |
| Hidden backend prerequisite | Material | Tiny supplied/local adapter using existing tooling; no full-stack framework |
| Congested lesson or assessment | Material | Reuse existing view and evidence; independently calibrate effort |
| Broken assessment identity | High | Successor ID, historical record and targeted regression checks |

## 8. Validation plan

After acceptance, compare all original outcomes and AS5 clauses with the
exact reviewed revision; preserve AS1–AS4, and limit AS6 changes to current
references. Verify O17's instructional and assessment mappings, six
required identities, all current references, unchanged course/module/lesson
counts and prerequisites. Add APP-specific regression coverage for the
nonconsecutive successor and required comparison, hydration, independent
task and privacy/measurement clauses. Check isolated test fixtures and
RFC links.

Exercise a minimal pinned local fixture where feasible: inspect initial
response HTML for the three variants, verify matched content, delayed or
disabled script behavior, deliberate mismatch and repaired interaction.
Report what actually ran, not a simulated trace as browser execution.
Run applicable curriculum, APP, regression, inventory, Markdown, link,
public boundary and Toolkit/consumer checks. Independent academic review
should challenge the learner with a changed freshness or interaction
constraint and evaluate the resulting choice. Learner workload, reviewer
consistency and accessible resource feasibility remain separate gates.

## 9. Open questions

Actual incremental learner/reviewer effort and accessibility of local
browser inspection workflows require independent review. Production
framework choice, streaming, partial hydration and distributed caching
depth remain optional specialization or later integration concerns.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/332#issuecomment-7339351649))
- **Decision date:** 2026-12-02
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Require a bounded measured comparison using one local view while preserving existing React implementation and advanced elective ownership.
- **Conditions:** Preserve all existing outcomes and assessment obligations, counts, prerequisites and local accessibility; independent review remains separate. No release, repin or status promotion.
- **Implementation pull request:** Submitted separately; merge evidence pending.
