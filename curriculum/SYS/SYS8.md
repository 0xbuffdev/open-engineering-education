# SYS8 — Systems Design & Production Engineering

**Program:** SYS — Systems Engineering
**Type:** `course`
**Prerequisites:** [SYS6](SYS6.md), [SYS7](SYS7.md)
**Duration:** 12–16 weeks
**Status:** `draft`
**Specification:** `v0.2.0`
**Expected workload:** 10–15 focused hours/week (provisional)

> [Systems Engineering](README.md) · [Course format](../../spec/course-format.md) · [Design guide](../DESIGN-GUIDE.md)

## Overview

**SYS8 converts already tested systems mechanisms into defensible operational architecture and a reviewable release decision.** [SYS6](SYS6.md) establishes replicated-state failure models, durability, quorum and consistency; [SYS7](SYS7.md) establishes workload characterization, measurement accuracy, capacity/queue analysis and privacy-safe telemetry. SYS8 does **not** teach a second consensus algorithm, reimplement profiler tools, duplicate APP product/web deployment, or assume paid Kubernetes/cloud certification. It teaches a distinct engineering obligation: making explicit choices about **service guarantees and SLOs, component/failure domains, delivery-model responsibility and capacity/cost decisions, overload and recovery budgets, secure configuration, reproducible lifecycle and compatibility, actionable alerting, tested incident/rollback procedures and independent go/no-go review**.

**Required cumulative work:** Select a previously assessed SYS4-style network service, SYS6-style replicated service or a publicly supplied functionally equivalent nonprivileged synthetic artifact. Publish a bounded service and operator scenario, compare two credible architectures and delivery arrangements, design SLI/SLO/error-budget policies and measured resource headroom, then provide a repeatable package with typed config, safe startup, health/readiness, clean shutdown, rollback constraints, a small monitoring/incident runbook and independent fault/recovery evidence. **Reuse the same service** for the architecture, capacity, lifecycle, readiness and unfamiliar-constraint assessments rather than create multiple unrelated products. Actual execution is required for locally testable startup, overload, fault, backup/restore or rollback paths; infrastructure beyond the learner's control can be modeled transparently. Use matched measured local configurations, explicit hosting assumptions and an independently checked cost and capacity comparison. Revisit the delivery decision after AS2 measurements are available; no APP7 or APP16 credit, cloud login or provider deployment is required.

**Precision in claims:** A service-level indicator must state **eligible observations, numerator, denominator, time window, missing data and user-visible success criteria**. A written objective is not a contractual SLA or evidence that a real service achieves it; an error budget is an explicit decision policy under a given sampling frame. SLOs, RTO/RPO, failure-domain independence, rollback and recovery are distinct claims. A three-replica local simulation has **one shared host/power/network fault domain**; synthetic partitions and a successful restart cannot establish geographic availability, physical disk persistence or a promised disaster-recovery window. An engineer may correctly **block a release** or document limited local readiness when required guarantees cannot be defended.

**Safe reference environment:** Stable Rust/Cargo, a nonprivileged Linux user, learner-owned temporary fixtures, loopback-only services and deterministic load/fault scripts, finite resource limits, synthetic secrets and a basic local process supervisor/script are sufficient. Optional container/VM and other open tooling may aid teaching, but no root, public Internet listener, commercial observability platform, organization-specific production access, real credential, paid cloud or mandated 24/7 on-call rotation is required. Source provenance and secure development are assessed as **bounded design and operating practices**, not a claim of compliance certification. Include accessible text equivalents to architecture diagrams and meaningful alternatives to external dashboards.

**Time and assessment integrity:** The **12–16-week** duration at **10–15 focused hours/week** (about 120–240 focused hours) remains provisional for study, design alternatives, bounded experiments, corrective changes, handoff and technical defense. These are estimates, not attendance or completion gates. All twelve original outcomes remain required, with O13 adding delivery-model comparison; five summative assessments remain required, with AS6 materially succeeding AS1. Historical decisions retain their original curriculum/spec revision.

## Learning outcomes

- **SYS8-O1:** Translate a systems brief into measurable functional requirements, workload assumptions and reliability/capacity targets.
- **SYS8-O2:** Select component boundaries, communication, persistence and consistency trade-offs from declared failure and resource constraints.
- **SYS8-O3:** Design explicit failure domains, redundancy, retries, circuit breaking and graceful degradation without inventing availability guarantees.
- **SYS8-O4:** Define service-level indicators, objectives and error-budget or risk policies appropriate to a bounded operating context.
- **SYS8-O5:** Estimate CPU, memory, disk, network and queue capacity from measured demand and include justified safety margins.
- **SYS8-O6:** Design secure nonprivileged configuration, secrets handling, limits and change-control policies for a systems component.
- **SYS8-O7:** Specify reproducible packaging, startup, readiness, health, deploy, rollback and version-compatibility behavior.
- **SYS8-O8:** Design actionable monitoring, incident detection, escalation and operator procedures using diagnosable service signals.
- **SYS8-O9:** Conduct risk-driven load, soak, fault and recovery exercises with independent safety and acceptance oracles.
- **SYS8-O10:** Compare architecture alternatives by total operational complexity, cost, performance and failure consequences.
- **SYS8-O11:** Perform an independent production-readiness review, documenting unresolved risks and legitimate release blockers.
- **SYS8-O12:** Defend a revised systems architecture after an unfamiliar failure, capacity or operational constraint.
- **SYS8-O13:** Compare feasible VM, container, managed-service and serverless delivery arrangements for a bounded systems service using measured local demand and capacity evidence, explicit shared responsibilities, cost and portability assumptions, and independently checked sensitivity to a changed operating constraint.

## Modules

### Module 1 — Systems Requirements, Workloads and Service-Level Contracts

#### Outcomes

- SYS8-O1
- SYS8-O4
- SYS8-O10
- SYS8-O11

#### Lessons

1. **From predecessor evidence to user-visible service semantics** — Use SYS6's measured consistency/recovery and SYS7's verified workload evidence to define a bounded service, legitimate users/operators, success, correct refusal, timeout and declared degraded behavior. Distinguish a listening process from an actually usable service, and identify which behavior remains unverified rather than reteach Raft or profiling.
2. **Workload envelope and seasonal demand** — Define request mix, payloads, concurrency, offered arrivals, burst/steady distribution, state size and expected growth using recorded synthetic fixtures; name which assumptions are measured versus hypothetical.
3. **User-centered SLI population and verifiable SLO objectives** — Define exact eligible events, success/failure/timeout and unknown-completion treatment, numerator/denominator, measurement window, missing telemetry and any justified exclusion. Select bounded correctness, latency or freshness objectives with units; a rapid incorrect response or excluded overload failure must not appear as SLO success.
4. **Error-budget arithmetic, policy and SLA boundaries** — Compute permitted/remaining bad events for a declared SLI window and account for low traffic, missing samples and nonstationary demand. Distinguish an internal objective and risk/change policy from a contractual SLA or independently established availability guarantee; show the decision consequence of an exhausted illustrative budget.
5. **Privacy, staffing and infrastructure constraints** — Record team size, maintenance capacity, data retention, access, available hosts, security restrictions, budget and legal/organizational obligations as explicit scenario assumptions, not an invisible mandatory enterprise environment.
6. **Acceptance and traceability matrix** — For each important functional, error-handling, SLO, overload, recovery and maintenance requirement, publish the observable evaluation, source artifact and legitimate failure condition; distinguish blocker from negotiable non-goal before selecting an architecture.

*Optional formative feedback:* Calculate the failure budget for a fixed synthetic request population; revise the numerator/denominator after discovering timeouts omitted from monitoring.

### Module 2 — Architecture Ownership, Consistency and Failure-Domain Decisions

#### Outcomes

- SYS8-O2
- SYS8-O3
- SYS8-O10
- SYS8-O13

#### Lessons

1. **Credible architecture options and rejection criteria** — Compare at least two suitable designs such as one deployable, split processes or a fixed replica group under identical traffic, staffing, state and failure assumptions. Quantify added protocols, ownership and operating burden, record the discarded alternative, and identify a changed constraint that would reverse the decision; do not presume microservices are automatically safer.
2. **Delivery models and responsibility boundaries** — Compare VM-hosted, container-packaged, managed-service and serverless arrangements for the same service contract. Distinguish virtualization/packaging from the provider operating model: a managed service may itself use containers or VMs and serverless may use containers. Map who owns artifact/runtime, OS patching, infrastructure configuration, network and identity policy, state/backup/restore, readiness, scaling, quotas and incident response. For each option identify one relevant portability or operational constraint and the evidence needed to establish it. Compare actual local execution with explicitly hypothetical or source-grounded hosted behavior. Reject an infeasible option rather than change the service contract silently.
3. **Data ownership and state transitions** — Map authoritative data, caches, queues, durable state and request identity to components and identify which transitions must be atomic, ordered or explicitly ambiguous after a failed call.
4. **Consistency, ambiguous outcomes and recoverable component replacement** — Map the actual SYS6 quorum/stale-read/dedup contracts onto allowed degraded operation, fail-closed cases, durable state and restart boundaries. Distinguish easily replaceable stateless processes from stateful recovery and show how retrying a non-idempotent effect or serving a minority strong read can violate the public service claim.
5. **Independent failure domains, correlated loss and redundancy limits** — Inventory process, host, disk, filesystem, power, network, rack and site failure domains and the single points shared by candidate architectures. Work through a three-process-on-one-host counterexample and the real conditions for independent redundancy, quorum or failover; a local process simulation does not establish geographic availability.
6. **Dependency graphs and critical paths** — Trace one client operation through front end, handler, persistence and any optional peer/dependency; label synchronous waits, retry edges, timeouts, queue bounds and first component to fail when one dependency stalls.
7. **Evidence-based architecture diagrams** — Produce a component, authority/data-lifecycle and failure-domain diagram or equivalent text table linked to public behavior and test fixtures; drawings without invariants are not substitutes for engineering reasoning.

### Module 3 — Capacity, Backpressure, Resilience and Recovery Objectives

#### Outcomes

- SYS8-O3
- SYS8-O4
- SYS8-O5
- SYS8-O9
- SYS8-O13

#### Lessons

1. **Measured multidimensional capacity and demand headroom** — Translate raw SYS7 offered/completed work into CPU seconds, active memory, temporary/steady disk bytes, network payload rate, file descriptors and queue-slot limits. Calculate at least one steady and one burst demand envelope under declared per-instance assumptions, choose justified headroom and reject treating a short peak benchmark as sustainable host capacity.
2. **Bounded queues and rejection semantics** — Select max connections, outstanding work, per-client and aggregate buffers, queue length and deadlines; calculate worst-case resource demand before tuning and show when fast refusal is safer than unbounded waiting.
3. **Timeout, retry and deadline composition** — Budget an end-to-end deadline across upstream/worker/dependency stages; model retry fan-out, max attempts, backoff with jitter and dedup/idempotency obligations to prevent cascaded overload or duplicate effects.
4. **Circuit breakers, bulkheads and degraded modes** — Specify state and trigger thresholds for circuit opening, half-open probes, resource isolation and recovery; compare against simpler immediate refusal and prevent breaker logic from silently inventing a strongly consistent answer.
5. **Fixed capacity, vertical changes and saturation** — Compare fixed capacity and vertical changes under measured per-configuration limits. Calculate admitted, queued or refused work under a changed demand, and check how a shared resource bottleneck limits safe useful work even with more capacity.
6. **Bounded horizontal scaling and ready capacity** — Analyze load-driven scale-up/down using only a small numerical model or free local executor. Compare a bounded stateless horizontal scaling model with the preceding fixed and vertical choices; distinguish desired from ready workers, specify a finite cap and startup delay, and derive admitted, queued or refused work under changed demand or instance failure. Work a case in which adding workers cannot increase capacity because of a shared bottleneck. Distinguish scaling stateless workers from safe scaling of quorum-bearing state; preserve quorum and durable-state safety. No automatic controller implementation is required.
7. **Memory, disk and retention growth** — Budget caches, WAL/snapshots, compaction temporary space, error logs and stale file retention over time. Identify a write-amplification or full-disk scenario where a service must stop acknowledging durability rather than keep accepting writes.
8. **RTO, RPO and consistent recovery points** — Set recovery-time and acceptable-data-loss objectives with actual event/clock and acknowledged-state boundaries, then define a version-compatible, access-controlled backup and restore point. Predict the allowed recovered state and the measured interval against the stated objectives.
9. **Independently verified restore** — Reopen a disposable target from the preceding recovery point and compare its recovered data against an independent oracle; a successful startup or copied directory is not proof of an RPO/RTO guarantee or site disaster recovery. Compare the observed recovery interval and state with the preceding predictions, retaining unsupported fault assumptions.
10. **Failure-budget-informed capacity choice** — Connect capacity, timeouts, rejected work and SLO bad-event policy, disclosing that intentional rejection may preserve safety while still consuming user-facing availability or latency budget.

### Module 4 — Secure Service Configuration, Trust and Supply-Chain Provenance

#### Outcomes

- SYS8-O6
- SYS8-O7
- SYS8-O10

#### Lessons

1. **Bounded threat model and truthful security assurance** — Identify untrusted clients, local filesystem users, operators, build dependencies and network peers for the nonprivileged fixture. Separate checksum/integrity, authentication, encryption and secure erase, and document precisely why loopback-only evidence or an SBOM cannot claim public Internet safety, regulatory compliance or security certification.
2. **Typed configuration and startup validation** — Specify schema, defaults, valid ranges and precedence for config file/environment/CLI settings; reject missing required credentials, impossible capacities, wildcard exposure and incompatible storage format before serving traffic.
3. **Least privilege and local isolation** — Run as a normal user on ephemeral loopback ports with restricted fixture paths and file permissions. Compare what OS permissions, Linux namespaces and a guest VM do without requiring privileged container configuration.
4. **Secret generation, storage and rotation boundaries** — Use only disposable synthetic tokens/credentials; never commit or log them. Demonstrate safe injection, redaction, replacement and revocation behavior, with honest limitations of environment variables, logs and host permissions.
5. **Input and resource abuse defenses** — Verify length/schema rejection, no arbitrary file/process action and bounded concurrent/queued work from earlier courses; apply explicit security acceptance rules instead of presuming safe Rust or a reverse proxy secures a service.
6. **Pinned provenance, authorized change and artifact evidence** — Record source revision, Rust toolchain, lockfile, dependencies, build artifact hash/inventory and reproducible commands. Specify who approves or cancels a configuration/release change, how secrets remain out of source and how risky changes are blocked or reverted; a digest or component inventory supports traceability but is not a security audit.

*Optional formative feedback:* Review a release config with an unsafe wildcard listener, a secret-bearing log field and an unbounded queue; select justified startup blockers and a safe revision.

### Module 5 — Reproducible Packaging, Rollout, Health and Rollback

#### Outcomes

- SYS8-O6
- SYS8-O7
- SYS8-O9
- SYS8-O10

#### Lessons

1. **Clean-checkout release artifact and safe owned paths** — Build a pinned Rust artifact from an inspectable checkout and declare executable, config, persistent data, log, backup and fixture/version identity. Establish restricted nonprivileged local directories, isolated temp/backup paths and cleanup rules that cannot overwrite or remove unrelated files; publish exact rebuild/start commands.
2. **Health, readiness and recovery-gated startup** — Distinguish liveness/progress of the process from *readiness to honor the published service contract*. Order configuration checks, durable replay, dependent state/quorum validation and listener/ready advertisement, with an independent bad-disk or lost-quorum fixture where process/TCP health remains positive but readiness must fail.
3. **Graceful stop, handoff and in-flight ambiguity** — Define stop-admission, bounded drain, cancellation, checkpoint or flush when applicable and hard-stop fallback. Distinguish client-visible acknowledgment from in-flight outcomes without pretending SIGTERM guarantees remote delivery.
4. **Rolling, blue-green and local replacement choices** — Compare recreate, staged local replacement and blue/green-style routing in terms of state ownership, readiness, spare capacity and client retry semantics; a cloud orchestrator is not necessary to reason about release order.
5. **Storage/protocol compatibility matrix** — Publish old/new binary, RPC and on-disk schema compatibility and a rollback-safe cut line; show why a forward-only schema/data migration can make reverting the program binary unsafe.
6. **Rollback drill and state preservation** — Run one bounded release change followed by a deliberately failed verification and corrective rollback or documented safe refusal; verify accepted data, configuration and error contract against independent fixtures.
7. **Release gates and artifact records** — Define minimum tests, dependency/source provenance, operator approval, synthetic fault pass, restore/rollback result and monitored post-release acceptance before a decision to promote or stop a build.

### Module 6 — Operational Signals, Actionable Alerts and Incident Procedures

#### Outcomes

- SYS8-O4
- SYS8-O8
- SYS8-O9
- SYS8-O11

#### Lessons

1. **User-visible symptoms, black-box probes and internal causes** — Use previously assessed SYS7 bounded metrics, logs, traces and client response oracles to choose a minimal SLO-linked alert signal. Contrast an actual black-box operation with internal CPU, queue, storage and quorum indicators, including a working process with failed client requests; require a specific operator action for each signal.
2. **Burn-rate alerts, low traffic and missing observations** — Hand-calculate an error-budget burn rate from eligible bad events and an exact observation window; distinguish paging-worthy fast burn from slower ticket response. Set minimum-sample, low-traffic, missing-telemetry, maintenance and deploy-noise rules so zero samples never masquerade as 100% reliability or a silent telemetry outage.
3. **Monitoring cardinality and privacy budget** — Bound per-label combinations, retained traces and diagnostic IDs, sanitizing payloads, secret values and user metadata. Explain how increased observability cost can itself saturate the service.
4. **Incident detection, roles and escalation** — Specify a small-team on-call scenario with incident severity, discoverer, decision owner, communications, first responder and optional escalation; document what can be supported with a solo maintainer rather than requiring a 24/7 enterprise rotation.
5. **First-minute stabilization and rollback decisions** — Distinguish user impact, suspected root cause and confirmed event; choose safe mitigation such as rejection, pausing rollout or isolating background work before invasive fixes.
6. **Status communication and factual timelines** — Draft an incident update with affected operations, time bounds, confidence level, mitigation and next checkpoint, while protecting identifying data and distinguishing measured events from inferences.
7. **Post-incident learning and prevention** — Build a blameless causal timeline, contributing conditions, detection gap, regression test, responsible follow-up and risk acceptance; do not attribute an outage solely to a worker when systemic causes remain.

### Module 7 — Controlled Load, Fault and Restore Readiness Exercises

#### Outcomes

- SYS8-O3
- SYS8-O5
- SYS8-O7
- SYS8-O8
- SYS8-O9

#### Lessons

1. **Bounded readiness experiment and independent demand oracle** — Use the same learner-owned SYS4/SYS6-derived service with numeric CPU, memory, storage, port, process and runtime caps. Predeclare normal, burst and overload traffic, offered/admitted/completed/error counts and separate expected client outcomes before running tests; calculate capacity and queue pressure without discarding slow or refused work.
2. **Dependency stall and retry storm** — Inject a delayed peer or handler and compare bounded timeout/retry/backoff/queue policy against a naïve unbounded retry history, keeping the load finite and independent of external hosts.
3. **Disk full and storage recovery** — In a disposable constrained directory or simulated adapter, inject full disk or failed sync, then verify correct refusal, preserved acknowledged state and documented restart/replay or supported restore.
4. **Readiness and liveness conflict** — Inject a missing quorum, corrupted local state or unavailable dependency while the process remains running. Confirm that readiness and monitoring communicate the contractual inability to serve strong operations.
5. **Failed rollout and rollback preconditions** — Exercise a newly built artifact/config, deliberately failed health or compatibility check, and safe rollback/hold decision; verify that no irreversible schema migration was silently undone.
6. **Backup restoration and integrity checks** — Recover a known fixture snapshot/backup into a clean isolated directory, compare independently derived key/state and refusal outcomes, and record which broader disaster-recovery properties were not tested.
7. **Soak, resource leakage and cleanup** — Run a bounded short-duration repetitive workload with finite data to inspect descriptor, queue, log and heap growth, then prove cleanup and disclose why such a test is not a months-long reliability demonstration.

### Module 8 — Architecture Decision Records, Cost and Independent Readiness Review

#### Outcomes

- SYS8-O1
- SYS8-O2
- SYS8-O4
- SYS8-O8
- SYS8-O10
- SYS8-O11
- SYS8-O13

#### Lessons

1. **Evidence-based architecture decision and operational cost ledger** — Write one concise architecture decision record with context, options, constraints, evidence, consequences and one threshold that would change the recommendation. Compare CPU, memory, storage redundancy, transfer, observability and staff/toil costs with shared units and explicit unknowns; do not invent provider prices or require documents divorced from a real decision.
2. **Compare delivery cost and decision sensitivity** — Reuse the same measured service configuration comparison. Translate useful-work capacity, CPU/memory, storage, network, requests, retention and operator effort into a declared monthly or other common budget period. Apply explicitly supplied or illustrative rates and quotas with units; distinguish fixed, variable and labor cost, omitted charges and provider assumptions. Test a changed demand, startup/availability constraint or transfer rate that could reverse the choice; check the arithmetic with an independently derived expectation. Report measured local inputs separately from modeled costs and provider behavior.
3. **Operational ownership and toil** — Estimate who can operate, troubleshoot, upgrade and restore the proposed system; include human-response time, unknown dependencies and repeated manual work as costs of an elaborate architecture.
4. **Independent release blockers versus educational completion** — Publish explicit contract-bound go/limited-go/no-go criteria distinct from passing a course. Treat accepted-data loss, unverified restoration, leaked credentials, unauthorized exposure, misleading health and unbounded capacity as blockers when material; document less critical risks with named ownership and evidence rather than declaring local educational success as production readiness.
5. **Evidence matrix and contradiction resolution** — Map SLO, failover, deployment, config security, runtime, recovery and operator handoff claims to actual artifact, test and observed result. Resolve cases where a promising diagram contradicts a negative exercise trace.
6. **Independent operator reproducibility** — Have another reviewer follow a cold-start, load, failure or rollback procedure against a fresh disposable environment, or use a clearly independent scripted variant with reviewer inspection; report confusing or unsafe steps rather than rewriting history.
7. **Go/no-go board and conditional decision** — Reach a defendable approve, block or limited local-release decision with named conditions, unresolved risks, time/owner for corrective action and a statement of what controlled tests cannot establish.

*Optional formative feedback:* Recompute the cost and ready-capacity decision under a changed workload, startup delay or transfer rate; check one predicted result against an independent calculation and explain whether the recommendation changes.

### Module 9 — Integrated Systems Design, Operational Handoff and Unseen Defense

#### Outcomes

- SYS8-O1
- SYS8-O2
- SYS8-O3
- SYS8-O4
- SYS8-O5
- SYS8-O6
- SYS8-O7
- SYS8-O8
- SYS8-O9
- SYS8-O10
- SYS8-O11
- SYS8-O12

#### Lessons

1. **One previously assessed service and measurable operating contract** — Reuse an existing SYS4/SYS6-style nonprivileged service or equivalent free fixture, not a new infrastructure product. Declare synthetic demand, legitimate operations, scoped SLI denominator/SLO, admission/retry contract, RTO/RPO goals, staffing and intentionally unsupported production claims, with independently checked success and refusal cases.
2. **Produce alternatives and one target architecture** — Compare at least two component/data-authority arrangements under measured demand, actual resource/failure constraints, ownership and operational complexity, retaining a decision rationale that can change with new evidence.
3. **Release package and assumption-sensitive capacity evidence** — Bring the same service through pinned clean-checkout build, typed configuration, safe synthetic secrets, bounded owned paths, readiness, shutdown and compatibility constraints. Publish CPU/memory/disk/network/queue headroom and recovery projections from measured SYS7 evidence with explicit assumptions, then test finite healthy/overloaded cases rather than present modeled availability as observed fact.
4. **Operational failure, independent restore and readiness decision** — Run bounded monitoring/alert, incident, dependency or resource failure and restore/rollback-or-hold fixtures against the same service, with independently predicted client/data outcomes. Obtain an independent fresh-start/release/recovery review or separately developed script with reviewer inspection; record contradictions, unresolved blockers and corrective action before recommending release.
5. **Defend an unfamiliar operational change** — Accept a reviewer-supplied new traffic spike, failed dependency, leaked config, unrecoverable disk or unsafe rollback scenario; form two competing hypotheses/architectural options before investigating and revise the decision with new evidence.
6. **Issue the responsible release recommendation** — Present the minimum evidence packet, measured and modeled guarantees, rejected design, remaining risks and a justified go/limited-go/no-go judgment, including why a student local rehearsal is not a production certification.

*Optional formative feedback:* Take a fresh reviewer constraint that invalidates the preferred rollout path and show how the choice, runbook and release gate must change without falsifying earlier evidence.

## Completion requirements

**Five required summative evaluations establish SYS8-O1–SYS8-O13.** AS5 evaluates the distinct unfamiliar-constraint defense outcome (SYS8-O12); AS2–AS4 and AS6 retain independently demonstrable evidence for O1–O11 and O13. Study exercises, optional cloud exercises, drawing architecture diagrams and attending incident simulations do not earn automatic credit. AS6 publishes and defends a service architecture and delivery-model decision; AS2 sizes its resource/recovery envelope; AS3 packages it safely; AS4 independently reviews and executes essential operations; AS5 challenges the design with a genuinely new constraint. A **single bounded service and its evidence** can satisfy all five assessments when the distinct competency claims are independently evaluated. No unsupported production deployment, paid service or formal compliance certification is required.

- **SYS8-AS6** — Measurable Service Contract, Architecture and Delivery-Model Decision
  - **Outcomes:** SYS8-O1, SYS8-O2, SYS8-O3, SYS8-O4, SYS8-O10, SYS8-O13.
  - **Work:** Define a concrete system and operating scenario with functional/user-visible success and refusal rules, workload envelope, SLI numerator/denominator, explicitly scoped SLO/error-budget policy and consistency/durability constraints. Compare **at least two viable component architectures** under the same failure domains, staffing, data ownership and resources; map each dependency, retry, quorum and degraded-operation boundary. Independently solve a small SLO/error-budget calculation including bad and missing requests. For the same service and operating scenario, compare VM-hosted, container-packaged, managed-service and serverless arrangements on the same user-visible correctness, state/durability, security and workload contract. Treat delivery and packaging categories as overlapping rather than mutually exclusive. Identify concrete plausible arrangements and explicitly reject unsupported options with reasons; retain at least two feasible delivery alternatives for the declared scenario. Do not weaken the original requirement to compare at least two viable component architectures. Publish a responsibility matrix covering artifact/runtime and OS maintenance, infrastructure configuration, network and identity boundaries, data custody/backup/restore, readiness, capacity/quota, incident response, portability and operator burden. Identify assumptions and a material limitation of each arrangement. Use version/date-labeled genuine provider documentation or a supplied scenario with declared assumptions; no live vendor price or paid execution is required. Reuse two actual local service configurations with matched useful work, independently specified expected results, raw repeatable observations and declared resource bounds. Examples include fixed worker/connection budgets or safe stateless worker counts. Prior SYS7 comparisons may be reused when the same service contract and comparable workload/resource conditions are established; otherwise execute a bounded comparison on the same local service. Preserve the applicable SYS7 repeated-trial discipline, offered/admitted/completed/refused/error accounting and measurement limits. Reuse or extend the existing AS2 baseline and changed-condition evidence where it meets these criteria. Never treat two local processes as independent cloud hosts. No additional application or production deployment. Use the measured capacity and resource evidence to derive a bounded demand/capacity worksheet for both feasible delivery alternatives. Compare fixed capacity, vertical changes and a modeled stateless horizontal policy; declare startup delay, desired versus ready capacity, finite maximum and shared resource bottleneck. Derive the expected admitted, refused or queued work under a changed demand or unavailable instance, including a case where additional workers do not increase safe capacity. Preserve the original state and quorum safety contract. State which assumptions prevent extrapolation to a hosted platform. The scaling model is not actual automatic reconciliation. Calculate an illustrative common-period total cost for both feasible delivery alternatives using explicit units and rates for compute/runtime or requests, persistent storage/backup, data transfer, observability and operator effort. Record material exclusions and uncertainty, including provider-specific fees and capacity constraints. Independently calculate or cross-check an expected cost and capacity result; compare with the worksheet. Change at least one material demand, price/transfer, startup or operating constraint and recompute the capacity, cost and responsibility consequences. State whether the choice reverses or remains justified, and the threshold or condition that would change it. No fabricated measurements, live vendor quotations or deployment claims. Begin with the original architecture and service contract; revisit the delivery decision after AS2 measurements are available. Record the final AS6 and AS2 evidence revisions consistently. Iteration does not waive either assessment or introduce an admission cycle. No separate summative submission.
  - **Criteria:** Success, error, timeout, unavailable/unknown and measurement-window semantics are unambiguous, and an SLI never hides rejected or timed-out eligible requests to fabricate reliability. Both alternatives preserve required correctness or explicitly reject requests rather than pretending stale state is strong; named shared-failure domains prevent unsupported independent-host/high-availability claims. The chosen architecture follows reasoned workload/cost/staffing/security trade-offs and documents what would change the decision. Calculations, limitations and excluded capabilities remain consistent with SYS6 safety guarantees and SYS7 offered-load evidence. An arbitrary SLO value or diagram without inspectable operations is insufficient. The learner compares the four named delivery arrangements without conflating packaging and service responsibility, and justifies at least two feasible alternatives and explicit rejection of incompatible options where applicable. The responsibility matrix identifies material network, state, maintenance, quota, portability and operational consequences rather than assuming managed infrastructure transfers all responsibility. Actual matched local observations and independent useful-work checks support the capacity estimates; hypothetical provider limits, costs, modeled scaling and untested availability are labeled separately. Correct arithmetic with explicit units and finite caps accounts for startup and ready capacity, saturation, shared bottlenecks and refused/queued demand; stateful and quorum safety is not weakened. Both cost alternatives use consistent workload and budget assumptions and an independently checked result; the changed-constraint calculation supports a defensible decision or documented refusal. No inference of hosted deployment, cloud certification, implemented autoscaling or commercial SLA follows from this work. Preserve the original AS1 architecture, SLO, consistency and safety criteria.
  - **Evidence:** Public requirements and SLI/SLO grammar, synthetic operation/workload fixture, error-budget arithmetic, component/data/authority/failure-domain and dependency graphs or accessible equivalents, two-option decision matrix, rejected alternative, safety/availability assumption ledger and trace-to-outcome register. Include a four-arrangement comparison and responsibility matrix, feasible alternatives and rejection rationale, named/versioned provider evidence or supplied scenario assumptions, raw matched local configuration observations or exact predecessor evidence references, independent correctness and capacity expectations, bounded scaling worksheet with ready-capacity and bottleneck cases, cost units/rates/unknowns and independent calculation, changed-constraint results and the final decision rationale. Link relevant AS2 evidence and distinguish local measurements, supplied facts, estimates and untested provider behavior. Retain original architecture, service and risk evidence.

- **SYS8-AS2** — Capacity, Overload, Dependency and Recovery Model
  - **Outcomes:** SYS8-O3, SYS8-O4, SYS8-O5, SYS8-O9.
  - **Work:** Calculate and publish CPU, memory, disk/temporary storage, file descriptor, network and work-queue budgets for a **measured baseline** and a changed peak-demand or failure scenario, using SYS7-style raw workload evidence. Include a numeric retry/deadline/queue policy, safety headroom and a defined RTO/RPO/restore-objective scenario. Execute **at least two bounded local experiments**, one involving overload, backpressure or dependency stall and one involving process restart, persistence error or controlled restore, with separately derived accepted/refused/recovered-state oracles.
  - **Criteria:** Units, service capacity, admitted versus offered demand, peak versus steady state and finite resource caps are mathematically consistent; headroom is justified by observations and assumptions, not declared a universal percentage. Timeout/retry/breaker/degradation rules do not accidentally cause unbounded fan-out, stale strong reads or duplicate non-idempotent effects. Tests show correct visible responses, bounded memory/queue/disk behavior and independently predicted recovery within the declared test fixture; missing independent hosts or real power failures do not become a guaranteed production SLA, physical RPO or RTO. SLO/error-budget impact counts refused and failed eligible operations according to AS6's contract.
  - **Evidence:** Capacity and resource ledger with two worked numeric regimes, benchmark configuration/raw results and confounders, failure-domain/retry-state policy, bounded load and controlled fault scripts/seeds, observed client work/queue/resource traces, recovery-state oracle and measured-versus-target RTO/RPO statement.

- **SYS8-AS3** — Secure Package, Startup, Health and Safe Change Lifecycle
  - **Outcomes:** SYS8-O6, SYS8-O7, SYS8-O8.
  - **Work:** Produce a clean-checkout build and **nonprivileged local operating package** for the same service: source/toolchain/dependency pinning, typed configuration and safe defaults, synthetic-secret injection/redaction, bounded data paths, startup/replay/readiness/liveness, clean stop and restart, release gates, and a **real scripted rollback or rigorously demonstrated incompatibility-aware refusal**. Publish a short operator runbook with one actionable alert/incident decision and a before/after release protocol/storage compatibility table.
  - **Criteria:** An independent tester reproduces baseline startup from synthetic data, valid/invalid config outcomes, permission and secret-handling tests, accurate readiness failure when a required dependency/quorum/storage state is unavailable, and bounded shutdown/recovery. No tested path exposes secrets in logs or publishes a wildcard listener accidentally. Rollback may proceed only when persisted schema, binary/protocol version and data state permit it, with an observed invariant-preserving correction or an explicit no-rollback blocker. Build digests/lockfiles support provenance but are not misrepresented as a security audit, and neither a Docker image nor a paid orchestrator is a mandatory output.
  - **Evidence:** Versioned source/build/run scripts and lockfile, declarative schema/example config with synthetic credentials, redacted logs/permissions checks, readiness/liveness transition tests, clean start/stop and release/rollback fixtures, compatibility matrix, operator playbook and unresolved risk statement.

- **SYS8-AS4** — Independent Operational Readiness and Incident Review
  - **Outcomes:** SYS8-O1, SYS8-O4, SYS8-O7, SYS8-O8, SYS8-O9, SYS8-O10, SYS8-O11.
  - **Work:** Prepare an independently reproducible readiness packet and have a **separate reviewer or explicitly independent scripted test plus reviewer inspection** follow a fresh start, service check, bounded failure/alert, restart/restore or rollback, and decision procedure. Demonstrate an actionable synthetic incident with a timeline, impact classification, symptom alert, mitigation, communication and risk register. Apply written go/limited-go/no-go acceptance criteria from before the review.
  - **Criteria:** The reviewer can distinguish proven source/test behavior from paper-only capacity/redundancy/production claims and verify at least one controlled incident and recovery or honest refusal without hidden organizational tools. Measurable SLI definitions and client-level failures inform the alert, including unknown/missing telemetry and minimum sample constraints. Material release blockers (unsafe data loss, corrupted/unrestorable state, exposed real secret, unauthorized listener, inaccurate health or unbounded overload) are neither hidden by a green build nor automatically waived because the service is educational. Reviewer discrepancies prompt a documented correction and rerun or a legitimate hold/no-go decision; privacy-safe artifacts and remaining risk ownership are preserved.
  - **Evidence:** Readiness checklist traced to outcome/acceptance claims, independent fresh-run logs/scripts, test results and negative cases, SLO/burn-rate or symptom-alert calculation, incident role/mitigation/status update, annotated fact-versus-hypothesis timeline, residual-risk and conditional release decision.

- **SYS8-AS5** — Unfamiliar Operational Constraint and Architecture Defense
  - **Outcomes:** SYS8-O12.
  - **Work:** Independently respond to **one previously unseen** bounded reviewer-supplied or transparently generated service/operational constraint, such as correlated disk failure invalidating redundancy, an overload-induced retry storm, exposure of a synthetic secret, irreversible schema migration, missing SLI observations or a partial restore. **Before** running further checks, state two plausible causal explanations or architecture choices, publish which changed assumption matters and predict a discriminating observation and one independently calculated consequence. Revise the same service's decision, bounded configuration, recovery procedure, risk or release verdict; test both the new negative and previously correct cases with finite local execution or explicitly labeled source-grounded modeling. This specifically evaluates **SYS8-O12 unfamiliar operational redesign and defense**, not automatic reassessment of unrelated security, capacity, architecture, fault-testing or independent-review outcomes.
  - **Criteria:** The learner identifies the exact changed operating assumption and violated service/recovery/security or release invariant, derives at least one consequence with consistent units, and discriminates plausible alternative causes before choosing a remedy. A minimal justified revision or no-go decision maintains published correctness, protected state, access constraints and an independently checkable regression, while stating staff/cost trade-offs and remaining unknowns. Local simulated resilience is not presented as physical high availability; a rehearsed checklist or changed design diagram alone cannot establish O12. **SYS8-O2/O3/O5/O6/O9/O10/O11/O13 remain independently mandatory under AS2–AS4 and AS6**, not automatically awarded from whichever single unfamiliar condition the reviewer selected.
  - **Evidence:** New scenario/seed, pre-measurement hypotheses or options, amended architecture/SLI/resource/compatibility ledger, discriminating trace and independently computed expected results, targeted change or release-refusal record, regression checks, accountable risk decision and a written/recorded/live technical defense.

### Curriculum ownership, accessibility and scope

SYS6 already assesses replicated logs, quorums, deduplication, durability and consistency safety; SYS7 already assesses profiling, queueing and telemetry measurement science; SYS4 already assesses the basic multi-client listener and overload correctness. SYS8 **consumes their evidence** for service-level targets, failure-domain architecture, delivery-model and cost decisions, resource headroom, nonprivileged secure operation, versioned release, actionable incident response and responsible go/no-go judgment. It distinguishes bounded delivery-model evaluation and modeled scaling from APP16's specialist self-service platform and actual autoscaling implementation. It does not add a mandatory cloud account, IaC platform, Linux root operation, commercial telemetry backend, new consensus engine, container orchestrator, real company secret or production traffic. [SYS9](SYS9.md) later integrates the chosen systems mechanism and operational-readiness evidence into a learner's independently defended capstone; SYS8 is still a `course`, not the capstone or credential authorization.

The reference is an unprivileged synthetic test service with finite traffic, resource and disk limits. Text operation tables, ASCII architecture/failure-domain diagrams and accessible reviewer notes can replace visual dashboard or whiteboard drawings without reducing causal assessment. Any incident and security exercise uses synthetic credentials and local fixtures, never unauthorized scans, live credential exfiltration, destructive recovery on user files or unsupported high-availability deployment claims. A systems design review may properly finish as **no-go** when important guarantees cannot be demonstrated: that can satisfy the educational reasoning outcomes without implying the actual product is release-ready.

### Assessment records and readiness

[RFC 0027](../../rfcs/0027-sys-delivery-capacity.md) replaces historical SYS8-AS1 with SYS8-AS6. The successor retains every original obligation and adds O13 delivery-model and capacity decision evidence. Historical decisions remain revision-bound; governed equivalent evidence must establish the new competency. Current completion requires AS2–AS6. Estimated incremental effort is 2–4 focused learner hours and 15–30 minutes of feedback when comparable prior evidence exists; additional setup or measurement may increase effort. These estimates remain unmeasured.

Records identify the source revision, release and fault fixtures, evaluated outcomes, independently predicted and observed service behavior, reviewer, release decision and blockers. Local rehearsal cannot establish production reliability. The course remains `draft` until learner testing and qualified review support a status change.

## Optional disciplinary references

These freely available sources support study and source accuracy. They are not hidden paid requirements or evidence of accreditation:

- [Google SRE Workbook — Implementing SLOs](https://sre.google/workbook/implementing-slos/) and [Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — user-centered indicators, objectives and operational release trade-offs.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — symptom-based, actionable monitoring and operational evidence.
- [AWS Builders' Library — Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) and [Avoiding insurmountable queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/) — bounded resilience and dependency-overload reasoning.
- [NIST SP 800-218 — Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) — risk-aware release provenance and security practices; this course does not claim NIST certification.
- [OpenTelemetry Metrics](https://opentelemetry.io/docs/specs/otel/metrics/) — portable concepts for counters, histograms and bounded telemetry attributes.
