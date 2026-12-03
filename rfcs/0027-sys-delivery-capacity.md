# RFC 0027 — Evidence-based delivery-model and capacity decisions in SYS8

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-03
- **Last updated:** 2026-12-03
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Add bounded delivery-model and capacity decision evidence to the
existing SYS8 architecture assessment. Use actual local measurements
and declared hypothetical hosting assumptions to compare VM,
container, managed-service and serverless delivery. Preserve the
real local operating package, recovery exercises and independent
release verdict. No cloud account or platform implementation is
required.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/e1906045381cfa10943c4f8943eced1683349c4a),
[SYS7](../curriculum/SYS/SYS7.md) O2/O5–O8 and AS1/AS3/AS4 establish
bounded actual measurement, offered versus completed demand,
queue/resource observations and comparative intervention evidence.
[SYS8](../curriculum/SYS/SYS8.md) O1–O12 and AS1–AS4 already require
two component architecture alternatives, SLI/SLO and cost/staffing
trade-offs, numeric capacity and recovery budgets, real secure
local lifecycle and independent operational review. Module 3
lesson 5 discusses autoscaling limitations; Module 8 lesson 1
discusses operational cost. These are strengths, not absent topics.

AS1 does not require a comparison of delivery models and their
different responsibility boundaries, or a cost/capacity decision
derived from a matched measured local comparison and a changed
hosting assumption. Component topology and delivery model are
distinct dimensions. A learner can pass AS1 by comparing two
local component architectures without investigating hosting
responsibility, portability or provisioning limits.

The bounded core-depth question is comparative judgment: the
ability to reason about a real service under different delivery
constraints, not to deploy it on four platforms.

[APP7](../curriculum/APP/APP7.md) O14/O15 and AS6 already require
hosting responsibility and budget/sensitivity comparison for a
full-stack deployment. [APP16](../curriculum/APP/APP16.md) O6/O7/O13/O18
and AS3/AS8 require actual developer self-service, policy and
resource reconciliation, and bounded automatic scaling with
independent task and isolation evidence under
[RFC 0023](0023-app-platform-autoscaling.md). SYS8 should not
duplicate those projects or require APP enrollment.

The scope review distinguishes role-appropriate delivery-model
evaluation from specialist self-service, autoscaling
implementation, enterprise integration, formal support-process
design and multi-team governance. Current operational
handoff and incident evidence remains required; it is not a
commercial service-management or cloud certification.

## 3. Proposed change

### Outcome and prerequisite boundary

Retain SYS8-O1–O12. Add:

- **SYS8-O13:** Compare feasible VM, container, managed-service
  and serverless delivery arrangements for a bounded systems
  service using measured local demand and capacity evidence,
  explicit shared responsibilities, cost and portability
  assumptions, and independently checked sensitivity to a
  changed operating constraint.

Map O13 to Modules 2, 3 and 8 and the AS6 successor to AS1.

Retain SYS6 and SYS7 direct prerequisites. Reuse their assessed
state safety, measurement and capacity evidence and completed
SEF7 network foundations. The learner needs no APP7 or APP16
credit, cloud login, paid infrastructure, container runtime,
privileged host access or multi-host environment.

### Instructional preparation

Add one focused Module 2 lesson after lesson 1:

**Delivery models and responsibility boundaries** — Compare
VM-hosted, container-packaged, managed-service and serverless
arrangements for the same service contract. Distinguish
virtualization/packaging from the provider operating model:
a managed service may itself use containers or VMs and
serverless may use containers. Map who owns artifact/runtime,
OS patching, infrastructure configuration, network and identity
policy, state/backup/restore, readiness, scaling, quotas and
incident response. For each option identify one relevant
portability or operational constraint and the evidence needed
to establish it. Compare actual local execution with explicitly
hypothetical or source-grounded hosted behavior. Reject an
infeasible option rather than change the service contract
silently.

Preserve the other Module 2 lessons and renumber them. Extend
Module 3 lesson 5 to compare fixed capacity, vertical changes
and a bounded stateless horizontal scaling model under measured
per-configuration limits. Include desired versus ready capacity,
startup delay, a cap, shared bottlenecks, overload/refusal and
the risks of applying stateless scaling arithmetic to quorum
or durable state. Use an independently calculated changed-demand
or failure case; no controller implementation is required.

Add a focused Module 8 lesson after lesson 1:

**Compare delivery cost and decision sensitivity** — Reuse the
same measured service configuration comparison. Translate
useful-work capacity, CPU/memory, storage, network, requests,
retention and operator effort into a declared monthly or other
common budget period. Apply explicitly supplied or illustrative
rates and quotas with units; distinguish fixed, variable and
labor cost, omitted charges and provider assumptions. Test a
changed demand, startup/availability constraint or transfer
rate that could reverse the choice; check the arithmetic with
an independently derived expectation. Report measured local
inputs separately from modeled costs and provider behavior.

Preserve all existing Module 8 cost, ownership, release
and independent review lessons. Renumber later lessons and
extend formative feedback with one changed cost/capacity
assumption and independent answer check.

### Assessment contract

AS6 succeeds AS1 (Measurable Service Contract, Architecture
and Delivery-Model Decision). Retain every original AS1
outcome, Work, Criteria and Evidence clause; add O13.

**Work addition:** For the same service and operating scenario,
compare VM-hosted, container-packaged, managed-service and
serverless arrangements on the same user-visible correctness,
state/durability, security and workload contract. Treat delivery
and packaging categories as overlapping rather than mutually
exclusive. Identify concrete plausible arrangements and
explicitly reject unsupported options with reasons; retain at
least two feasible delivery alternatives for the declared
scenario. Do not weaken the original requirement to compare
at least two viable component architectures.

Publish a responsibility matrix covering artifact/runtime and
OS maintenance, infrastructure configuration, network and
identity boundaries, data custody/backup/restore, readiness,
capacity/quota, incident response, portability and operator
burden. Identify assumptions and a material limitation of each
arrangement. Use version/date-labeled genuine provider
documentation or a supplied scenario with declared assumptions;
no live vendor price or paid execution is required.

Reuse two actual local service configurations with matched
useful work, independently specified expected results, raw
repeatable observations and declared resource bounds. Examples
include fixed worker/connection budgets or safe stateless
worker counts. Prior SYS7 comparisons may be reused when
the same service contract and comparable workload/resource
conditions are established; otherwise execute a bounded
comparison on the same local service. Preserve the applicable
SYS7 repeated-trial discipline, offered/admitted/completed/
refused/error accounting and measurement limits. Reuse or
extend the existing AS2 baseline and changed-condition
evidence where it meets these criteria. Never treat two
local processes as independent cloud hosts. No additional
application or production deployment.

Use the measured capacity and resource evidence to derive a
bounded demand/capacity worksheet for both feasible delivery
alternatives. Compare fixed capacity, vertical changes and
a modeled stateless horizontal policy; declare startup
delay, desired versus ready capacity, finite maximum and
shared resource bottleneck. Derive the expected admitted,
refused or queued work under a changed demand or unavailable
instance, including a case where additional workers do not
increase safe capacity. Preserve the original state and
quorum safety contract. State which assumptions prevent
extrapolation to a hosted platform. The scaling model is
not actual automatic reconciliation.

Calculate an illustrative common-period total cost for both
feasible delivery alternatives using explicit units and rates
for compute/runtime or requests, persistent storage/backup,
data transfer, observability and operator effort. Record
material exclusions and uncertainty, including provider-specific
fees and capacity constraints. Independently calculate or
cross-check an expected cost and capacity result; compare
with the worksheet. Change at least one material demand,
price/transfer, startup or operating constraint and recompute
the capacity, cost and responsibility consequences. State
whether the choice reverses or remains justified, and the
threshold or condition that would change it. No fabricated
measurements, live vendor quotations or deployment claims.

Begin with the original architecture and service contract;
revisit the delivery decision after AS2 measurements are
available. Record the final AS6 and AS2 evidence revisions
consistently. Iteration does not waive either assessment or
introduce an admission cycle. No separate summative submission.

**Criteria addition:** The learner compares the four named
delivery arrangements without conflating packaging and service
responsibility, and justifies at least two feasible alternatives
or explicit rejection of incompatible options. The responsibility
matrix identifies material network, state, maintenance, quota,
portability and operational consequences rather than assuming
managed infrastructure transfers all responsibility. Actual
matched local observations and independent useful-work checks
support the capacity estimates; hypothetical provider limits,
costs, modeled scaling and untested availability are labeled
separately. Correct arithmetic with explicit units and finite
caps accounts for startup and ready capacity, saturation,
shared bottlenecks and refused/queued demand; stateful and
quorum safety is not weakened. Both cost alternatives use
consistent workload and budget assumptions and an independently
checked result; the changed-constraint calculation supports
a defensible decision or documented refusal. No inference of
hosted deployment, cloud certification, implemented autoscaling
or commercial SLA follows from this work. Preserve the original
AS1 architecture, SLO, consistency and safety criteria.

**Evidence addition:** Include a four-arrangement comparison
and responsibility matrix, feasible alternatives and rejection
rationale, named/versioned provider evidence or supplied
scenario assumptions, raw matched local configuration
observations or exact predecessor evidence references,
independent correctness and capacity expectations, bounded
scaling worksheet with ready-capacity and bottleneck cases,
cost units/rates/unknowns and independent calculation,
changed-constraint results and the final decision rationale.
Link relevant AS2 evidence and distinguish local measurements,
supplied facts, estimates and untested provider behavior.
Retain original architecture, service and risk evidence.

AS2 retains its actual workload/fault/recovery obligations;
update only the reference to the service contract from AS1
to AS6. AS3 and AS4 remain unchanged. AS5 retains the
independent unfamiliar defense; update its predecessor
reference and independently required outcomes to include O13.
Update overview, completion declaration, historical successor
note, catalog and consistency regressions.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain existing component comparison only | No added work | Delivery responsibility and measured cost sensitivity not required | Reject |
| Mandate APP7 or APP16 | Existing broad deployment experience | Cross-program dependency and duplicated projects | Reject |
| Require four real cloud deployments or an autoscaler | More tool experience | Unnecessary cost/access and specialist overlap | Reject |
| Integrate bounded comparison into AS1 successor | Direct evidence of operational judgment with local access | Additional bounded analysis and review | Prefer |

## 5. Impact assessment

### Existing courses and programs

SYS8 retains nine modules, five assessments, 12–16 weeks,
SYS6/SYS7 prerequisites and draft status. Two lessons raise
59 to 61; O13 raises twelve outcomes to thirteen. AS6
materially succeeds AS1. SYS retains ten courses and
51 assessments; program outcomes rise from 133 to 134.
The other nine course contracts remain unchanged.

Estimate 2–4 focused learner hours and 15–30 minutes of
feedback when comparable predecessor evidence exists;
additional setup or missing comparable measurement can
increase effort. These estimates are unmeasured.
Use learner and reviewer evidence to recalibrate.

### Implementations

Use the existing course format and ordinary local tools;
a text table, hand worksheet or reproducible script is
sufficient for the comparison. No new Toolkit interface,
provider integration, autoscaling controller or mandated
deployment artifact.

### Evidence and status labels

Historical AS1 decisions remain revision-bound. Equivalent
evidence must establish the additional O13 criteria.
Existing SYS7/8 execution remains mandatory; illustrative
budgets do not establish production cost or commercial SLA.
Independent academic acceptance and learner feasibility
remain separate.

### Conformance

No specification or conformance rule change. Preserve the
new assessment identifier in current source consumers;
immutable prior releases remain unchanged.

### Licensing and governance

No license or governance-policy change. Public steward
acceptance is required before normative implementation.

## 6. Compatibility and transition

Preserve original AS1 obligations under AS6. Current
completion requires AS2–AS6; preserve AS2–AS5 identifiers.
Correct current assessment references including the AS2
SLO contract and AS5 independent-evidence declaration.
Update explicit SYS8 successor checks without weakening
other courses' identity checks. No release or repin.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Comparing overlapping model labels as exclusive products | Require concrete arrangements and responsibility matrix |
| Treating local benchmarks as provider measurements | Label observations, assumptions and extrapolation limits |
| Hiding saturated shared resources or unsafe quorum changes | Ready-capacity and finite-cap oracle plus state safety |
| Fabricated pricing or unsupported production claims | Explicit illustrative rates, exclusions and sensitivity |
| Duplicating APP16 | No self-service platform or controller implementation |
| Additional workload or unavailable tools | Reuse existing service/evidence and calibrate with actual learners |

## 8. Validation plan

After acceptance compare original outcomes and assessment
clauses with the reviewed baseline. Verify O13 teaching and
assessment mapping, both new lessons, preserved AS2–AS5
obligations, exact successor references, counts and catalog.
Check explicit feasible alternatives, provenance, matched local
evidence, finite-cap/ready-capacity arithmetic, shared-bottleneck
case, cost sensitivity and refusal criteria in targeted SYS
consistency regressions. Run relevant hosted validation,
inventory, Markdown, links, public boundaries, source-pinned
export and installed-consumer checks.

Independently work a small illustrative capacity and cost
example before approving the instructional materials; verify
the oracle, units, workload and changed constraint. Check
that actual comparable measurements can be reused or acquired
on a modest unprivileged host. The example is not learner
validation or a hosted deployment experiment.

## 9. Open questions

Independent reviewer agreement, measured learner effort and
resource feasibility remain open. Full self-service platform,
autoscaling implementation, enterprise architecture, formal
support-process and multi-team governance depth remain
specialist scope. Current course completion is not evidence
of commercial cloud or service-management certification.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/348#issuecomment-7366464903))
- **Decision date:** 2026-12-03
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish bounded delivery-model evaluation from measured local capacity and independently checked cost sensitivity, preserving actual SYS operation and APP specialist responsibilities.
- **Conditions:** Retain all original outcomes and assessment obligations, prerequisites and free local access; no hosted deployment or controller required. Independent academic, resource and learner/reviewer validation remain separate. No release, repin or status promotion.
- **Implementation pull request:** [#349](https://github.com/0xbuffdev/open-engineering-education/pull/349), merged at `a406289e9710c24754d46af032d7b456b4537742`. Applicable hosted and independent learner validation remain separate.
