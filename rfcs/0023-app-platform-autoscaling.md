# RFC 0023 — Bounded platform autoscaling in APP16

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-02
- **Last updated:** 2026-12-02
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Require a small actual metric-driven horizontal autoscaling mechanism
within the existing APP16 elective platform slice. Reuse its durable
intent, scoped execution authority, local resource reconciler and
two-consumer isolation. Compare fixed capacity with a bounded policy,
including readiness, delayed or missing metrics, safe scale-down and
recovery. Preserve APP7 and APP8 core boundaries; no mandatory cloud,
Kubernetes cluster or new platform project.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/6f182a017b9319e9ba252198625ff5a41ad3445b),
[APP7](../curriculum/APP/APP7.md) O3/O6/O8 establish running service
lifecycle, provisioning and controlled release. [APP8](../curriculum/APP/APP8.md)
O3–O5, Module 5 and AS1/AS2 establish measured capacity, replica/pool
limits, overload and fairness; a learner need not implement an
automatic feedback controller. Those core contracts are substantial
and do not require a live multi-replica deployment or orchestration
platform. Do not silently broaden core graduation.

[APP16](../curriculum/APP/APP16.md) O6–O10/O13, Modules 5 and 8,
and AS3–AS5 already require actual scoped resource reconciliation,
quotas, readiness, durable desired/observed state, execution-time
authorization and recovery. However, a manually requested resource
change or a bounded provisioning queue is not automatic capacity
adjustment from a measured service signal. No existing required
assessment specifically establishes that control loop.

The [Kubernetes horizontal autoscaling documentation](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/)
illustrates a feedback controller, metric-driven desired scale,
readiness considerations, tolerance, rate and stabilization policies.
Use these as transferable concepts, not a requirement to install
Kubernetes or reproduce its algorithm. The bounded elective depth
is application-service replica scaling, not node/cluster autoscaling,
distributed scheduler development or provider operation.

## 3. Proposed change

### APP16 — explicit outcome

Retain O1–O17 unchanged. Add:

- **APP16-O18:** Implement, observe and defend a bounded metric-driven
  horizontal autoscaling policy for a locally running owned service;
  reconcile desired and ready capacity within resource and authority
  limits, manage delayed or unavailable signals and safe scale-down,
  compare fixed and automatic capacity under matched workload, and
  verify recovery, tenant isolation and user-task correctness.

Map O18 in Modules 5 and 8 and in AS8, the successor to AS5.
Clarify the overview that bounded autoscaling belongs to the platform
elective. APP16 still does not require APP8, SYS, Kubernetes, a cloud
subscription or production infrastructure.

### Instructional preparation

Insert one focused lesson after Module 5's existing lesson 6:

**Bounded capacity policy and ownership** — Trace observed demand to
a desired replica count with explicit units, minimum/maximum, total
resource and connection budgets, readiness, scale-rate limits,
hysteresis or stabilization and an authorized policy revision.
Work a small numerical example, explain startup delay and shared
bottlenecks, and distinguish desired, starting, ready and draining
instances. A scale policy does not authorize arbitrary resource actions.

Insert one focused lesson after Module 8's existing lesson 7:

**Observe, reconcile and recover an autoscaling loop** — Run a
small load-driven local controller against one owned service;
compare fixed capacity and automatic scaling, diagnose missing/stale
metrics and oscillation, interrupt the reconciler and observe real
resource recovery. Verify draining, user-task outcomes, quota,
identity and independent inventory before defending the policy.

Renumber later lessons without changing their content. Keep the two
distinct investigations because the policy and resource authority
model precedes actual dynamic failure testing; do not compress
them into the existing quota or incident lessons.

### Assessment contract

AS8 succeeds AS5 (platform reliability, fault recovery, developer-facing
SLO and bounded autoscaling). Retain all original AS5 outcomes and
Work, Criteria and Evidence obligations. Add O18.

**Work addition:** Reuse the same two-consumer platform, its real
running service resources, local workload and persisted controller.
Select one consumer-owned service with repeatable synthetic requests
and independently specified expected task results. Keep the second
consumer's service running and verify its resource and task outcomes.
Use a small bounded replica group of the same immutable tested
service artifact for the first consumer; for example one to three
unprivileged local processes or containers behind an existing or
small local dispatch adapter. The global resource budget includes
both consumers, pending starts and draining instances; choose a
feasible cap for the available host. No cluster, privileged host
access, paid service or separate application is required.

Implement or configure a real automatic control loop that samples
a meaningful actual demand/pressure signal (for example request
arrival rate, bounded queue depth or in-flight work), records the
sample time and validity, computes a desired count using an explicit
capacity assumption, and applies bounded actions through the
existing owned-resource reconciler. Record the authoritative policy
revision, minimum/maximum, maximum change rate, tolerance or
stabilization window, observation interval, startup delay, total
resource/connection allowance and pause/manual override contract.
Recheck current owner, policy and quota at the actual execution
boundary; reject forged, revoked or stale policy updates. Serialize
or otherwise safely coordinate scaling and manual lifecycle changes;
the controller must not race an authorized retirement or recreate
a retired service. Use real ready-service probes and dispatch only
to ready owned instances. On scale-down stop new work to the
selected instance and bound draining/termination; account for
unfinished or uncertain work, with no claim that a timeout reverses
committed effects. Use synthetic requests and avoid a second
persistent data store or new distributed-state mechanism.

State independent expected outcomes for low, sustained high,
near-threshold oscillating and reduced demand, delayed readiness,
stale/missing/invalid samples and controller interruption after an
actual resource effect but before status update. Demonstrate
automatic scale-up and scale-down through actual resource inventory,
readiness and successful task observations. For missing, invalid or
stale metrics, use a conservative documented behavior that cannot
trigger unsafe scale-down or unbounded scale-up. Bound retries,
surface degraded/unknown state, preserve policy history or use a
conservative restart window, and verify reconciliation against real
inventory without duplicate replicas or cross-consumer changes.
Exercise an in-flight request during scale-down and a policy/override
or quota rejection, checking both consumers. Show at least one
causal failing-before/passing-after autoscaling regression.
Retain the original distinct platform fault and failed finalizer
exercise; it is not replaced by the scaling experiment.

Compare a fixed-capacity baseline and the automatic policy under the
same bounded arrival schedule, fixture, artifact, host and
observation window, with repeated runs and variation. Record observed
ready/desired counts, pending and draining resources, sampled signal,
decision/reason, task success/denial/error/timeout, queue or latency
observations, time-to-ready, scale changes and resource-hours or
instance-seconds. Show a cap or bottleneck where more replicas cannot
solve the problem, and explain the relation to admission/backpressure
and shared limits. Defend the appropriate policy; fixed capacity
may be the better operational choice even after demonstrating an
actual functioning autoscaler. No production capacity or cost claim
follows from a small local experiment.

**Criteria addition:** Actual demand observations cause real bounded
scale-up and scale-down, not just a predicted count, mocked resource
or manually edited replica setting. The declared policy controls
ready versus desired capacity, rate, stabilization, stale/invalid
signals, resource/connection caps and readiness/draining. Independent
actual inventory proves authorized ownership, unchanged other-consumer
resources, no duplicates after restart, correct retirement and
bounded uncertain work; no policy update or scaling action bypasses
current authorization or resource limits. The in-flight and
fault/recovery tests establish observed task outcomes, including
failures and limits, not just controller health. Fixed and automatic
capacity are compared under matched conditions and with honest
variation, resource cost and limitation notes. The learner explains
why scaling is not a substitute for correcting shared bottlenecks,
safe overload handling or authorization. All preceding platform
incident, SLO, fault, cleanup and runbook requirements remain
mandatory.

**Evidence addition:** Extend the same incident/SLO evidence with
versioned autoscaling policy/controller or configuration and workload,
independent expected-result and resource/authority limits, timestamped
metric/desired/ready/draining and actual inventory traces, matched
fixed/automatic run results, user-task and in-flight observations,
stale/missing signal and restart/override/retirement regression
evidence, both-consumer isolation and resource-time calculation,
a documented operator pause/recovery path and justified scaling
decision. Label synthetic load and untested guarantees. Link existing
accepted resource, authority and incident evidence rather than copy
it. No separate summative submission.

AS1–AS4 and AS6 remain unchanged. AS7 integrates previously accepted
results with an unfamiliar bounded change; update only its current
AS5 references to AS8, without repeating the autoscaling experiment.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain capacity reasoning and manual provisioning only | No extra work | Does not establish a feedback controller | Reject for elective depth |
| Require autoscaling in APP7 or APP8 core | Common implementation experience | Expands graduation and contradicts current local scope | Reject |
| Require Kubernetes or managed cloud autoscaling | Real provider-specific experience | Setup, privilege, resource and access barriers | Reject as mandatory |
| Reuse APP16 local resource controller | Actual effects, authority and feedback with existing project | Adds a bounded experiment and reviewer effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

APP16 retains eleven modules, seven independently decidable
assessments, APP6 and APP7 prerequisites, elective classification,
draft status and 14–18-week duration. Two focused lessons raise
81 to 83 lessons; O18 raises seventeen to eighteen outcomes.
AS8 succeeds AS5. APP7, APP8, APP9 and all other courses remain
unchanged. No new core prerequisite or graduation obligation.

Estimated incremental learner effort: 2–3 focused hours for the
small policy and local adapter, 2–3 hours for controlled experiments
and evidence, and 20–40 minutes of reviewer time. These are unmeasured
planning estimates; a supplied adapter or configured equivalent
is acceptable if the learner can explain, exercise, diagnose and
defend actual behavior. Reuse the existing worker, authority and
inventory rather than build a new orchestrator. Independent
calibration may require further scope or lesson adjustments.

### Implementations

The current course format suffices. On separately approved release,
update derived views, outcome and assessment identities. Existing
free locally controlled tools and small unprivileged process or
container fixtures suffice. Require no public endpoint, paid
service, cloud identity or production load.

### Evidence and status labels

O18 requires direct evidence at the successor revision. Local
feedback and resource observations do not establish production
availability, multi-node resilience or Kubernetes proficiency.
Historical decisions remain revision-bound.

### Conformance

No global conformance rule change. APP16 completion requires all
seven current decisions. Elective evidence cannot become a hidden
APP core requirement.

### Licensing and governance

No changes. Use owned disposable resources, lawful synthetic
fixtures and freely available tools.

## 6. Compatibility and transition

AS8 materially succeeds AS5. Preserve original O1–O17 and the
original AS5 Work, Criteria and Evidence. Update the instructional
summary, Module 11 prior-evidence references, current completion
declaration and AS7 Work, Criteria and Evidence references to name
AS1–AS4, AS8 and AS6 explicitly, plus AS7 for completion.
Retain historical AS5 records; governed equivalent evidence must
establish O18. No release, repin or status promotion follows
automatically.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Runaway scaling or host exhaustion | High | Actual global quota, rate, bounded starts and explicit cap |
| Stale metrics or flapping | Material | Timestamp validity, stabilization and restart/failure tests |
| Lost work on downscale | High | Readiness, stop admission, bounded drain and honest uncertain outcomes |
| Unauthorized or duplicate effects | High | Current execution authority, serialized lifecycle and independent inventory |
| Confusing local experiment with production | Material | Matched local runs and explicit limits |
| Elective expansion into core | High | Preserve APP7/APP8/APP9 contracts and prerequisites |
| Excess learner or host requirements | Material | Reuse small two-consumer local fixture; independently calibrate |

## 8. Validation plan

Following acceptance, compare all original outcomes and AS5 clauses
against the exact reviewed revision. Preserve AS1–AS4/AS6, restrict
AS7 changes to current references, confirm O18 mappings, lesson
sequence, seven current identities, metadata and unchanged core
courses. Add APP regressions for nonconsecutive assessment IDs,
original incident/cleanup obligations and explicit feedback,
authority, quota, readiness, missing metrics, drain, restart and
matched comparison requirements. Validate RFC links and isolated
fixtures.

Where feasible exercise an unprivileged local fixture with real
owned processes, demand-driven scale-up/down, bounded cap,
stale sample and interrupted reconciliation. Independently inspect
actual resource inventory and both consumers, test in-flight work
and report observed results separately from simulated signals or
analytical calculations. Run applicable curriculum, APP, regression,
inventory, Markdown, links, public boundaries and Toolkit/consumer
checks. Independent academic review should challenge an altered
startup time or shared-capacity constraint and assess the resulting
policy. Learner workload, reviewer consistency and accessible
resource feasibility remain separate gates.

## 9. Open questions

Actual low-resource host feasibility and incremental learner/reviewer
effort require calibration. Multi-node scheduling, vertical and
cluster/node autoscaling, provider-specific quotas and production
capacity assurance remain specialist scope questions; no new
SYS or APP prerequisite is adopted.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/337#issuecomment-7340540312))
- **Decision date:** 2026-12-02
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish actual bounded local metric-driven autoscaling within the existing elective platform reconciler while retaining original incident obligations and APP core boundaries.
- **Conditions:** Preserve original outcomes and assessment obligations, elective prerequisites, local access and safety; independent learner/reviewer and academic feasibility remain separate. No release, repin or status promotion.
- **Implementation pull request:** Submitted separately; merge evidence pending.
