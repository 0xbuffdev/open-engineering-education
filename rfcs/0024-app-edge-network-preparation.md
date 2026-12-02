# RFC 0024 — Network preparation and evolving delivery techniques in APP14

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-02
- **Last updated:** 2026-12-02
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Make the bounded network-policy preparation needed for the APP14 elective
explicit and assess a comparison of programmable forwarding, modern
multiplexed transport and edge delivery against one existing application
task. Preserve APP3 and APP7 as the direct prerequisites. Neither SYS
nor SEC coursework becomes a prerequisite or a core APP obligation.
Use actual local gateway evidence and a clearly distinguished,
reproducible small network-policy model or local network experiment.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/2da450a61332af2c46973d7d5a7c14c1c4074ce5),
[APP1](../curriculum/APP/APP1.md) O2–O5/O8 and AS1/AS2 establish
qualified connectivity, IP addressing, routing, transport, DNS and
TLS reasoning. [APP3](../curriculum/APP/APP3.md) establishes server
authorization and [APP7](../curriculum/APP/APP7.md) establishes actual
local ingress, proxy trust, runtime networking and deployment isolation.
[APP14](../curriculum/APP/APP14.md) AS1 already requires actual protocol,
TLS, trusted metadata and direct-origin authorization checks; AS3
requires admission, AS4 requires delivery/transport measurements,
and AS5 requires origin/gateway failure and recovery. AS6 compares
local gateway, CDN and optional edge compute.

These contracts do not independently establish a network forwarding
and segmentation policy exercise, or an explicit comparison of
controller-programmed forwarding with transport and edge techniques.
HTTP routing and rejection are not necessarily IP forwarding or
network-layer denial. An application gateway is not evidence of
software-defined network deployment.

The [RFC 7426 SDN terminology](https://www.rfc-editor.org/rfc/rfc7426)
distinguishes forwarding and control responsibilities and abstraction
layers. [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) and
[RFC 9114](https://www.rfc-editor.org/rfc/rfc9114) describe QUIC
transport and HTTP/3 respectively. Use these stable sources to
explain and compare mechanisms rather than require a particular
controller, switch, provider or emerging physical network.

The intended elective depth is evaluation, supported by a bounded
network-policy application. The full routing/security specialist
competency remains with the relevant SYS/SEC owners; do not claim
equivalence from APP1 or APP14 alone. No wholesale specialist
curriculum import or new course is justified.

## 3. Proposed change

### APP14 — explicit preparation and outcome

Retain O1–O17 unchanged. Add:

- **APP14-O18:** Verify a bounded network path and segmentation policy
  using explicit forwarding, subnet and trust assumptions; compare
  controller-programmed forwarding, modern multiplexed transport and
  edge delivery against latency, reliability, isolation and
  interoperability requirements, distinguishing local observations,
  reproducible models and unsupported deployment claims.

Map O18 in Modules 3 and 12 and AS8, the successor to AS6.

Disclose the preparation in the overview: use prior APP1 network and
transport evidence and APP3/APP7 authorization and ingress work as
inputs. Before the evolving-technique comparison, establish a bounded
route/subnet/segmentation and policy check through the Module 3
worked investigation. Learners may reuse applicable reviewed SYS/SEC
or equivalent evidence if it meets the specific task and current
criteria, but no SYS/SEC enrollment or credential is required. Where
a prerequisite mechanism is unfamiliar, provide a self-contained
local or supplied executable model, worked example and feedback.
The preparation forms part of AS8 evidence, not a separate entrance
exam or hidden assessment.

### Instructional preparation

Insert one focused lesson after Module 3's existing lesson 4:

**Forwarding, segmentation and application trust** — Work a small
address/subnet/longest-prefix and forwarding example with default
routes, a middlebox and two zones; compare expected allowed/denied
packet paths with an independently inspectable local or executable
model trace. Distinguish network-layer policy from gateway routing,
TLS peer identity and origin authorization. Diagnose a wrong route
or overly broad rule; use synthetic addresses and owned resources.

Insert one focused lesson after Module 12's existing lesson 5:

**Compare programmable networks, transport and edge placement** —
Trace control-plane intent, versioned forwarding rules and observed
data-plane behavior in a small SDN-style model; compare a static
configuration, controlled rule update and failure. Relate multiplexed
transports and edge placement to latency, failure, security and
interoperability, keeping the mechanisms distinct. Use the same
gateway task and evidence; no deployed SDN fabric or public CDN
is required.

Renumber later lessons without changing their content. These are
distinct additions because foundational path/policy preparation
must precede evaluation of evolving architectures.

### Assessment contract

AS8 succeeds AS6 (global/edge economics, network preparation and
evolving delivery architecture defense). Retain every original AS6
outcome and Work, Criteria and Evidence clause. Add O18.

**Work addition:** Use the same local APP3/PostgreSQL origin,
APP14 gateway and actual shared cache. Identify the prior APP1
address/routing/transport evidence and APP3/APP7 trust/ingress
evidence, then independently establish a small network-policy
preparation exercise before comparing designs. Declare a synthetic
client, gateway and protected origin in at least two logical zones,
IPv4 or IPv6 prefixes, a route table with overlapping prefixes and
default or no-route behavior, a controlled middlebox policy and
the intended allowed/denied flow matrix. Explain next hop,
longest-prefix selection, forwarding direction, any translation
of addresses, protocol/port and return path assumptions. A supplied
model or existing equivalent evidence is acceptable only when the
learner can rerun the relevant cases, predict their results
independently and diagnose the changed constraint; a static diagram
or copied packet output is not sufficient.

Execute the bounded routing and segmentation policy in an owned
unprivileged local environment or a supplied/learner-authored
deterministic executable packet-path model with inspectable rules
and traces. Distinguish actual network enforcement from model
observations. Test allowed client-to-gateway and gateway-to-origin
flows, forbidden direct-origin and cross-zone flows, a missing
route or overly broad rule, then repair and recheck. Separately
reuse actual local AS1/AS3/AS5 protocol framing, TLS trust
termination, admission, direct-origin denial and gateway/origin
failure evidence. Verify real HTTP and authoritative origin
outcomes; a proxy 403 does not establish a packet drop, and
network segmentation cannot replace server authorization.

Using the same policy scenario, compare a static forwarding
configuration with a small SDN-style programmable data-plane
model: express desired policy separately from forwarding rules,
apply a controlled policy update, inspect actual executed model
or local flow decisions, and test stale/partial rule application
or loss of controller availability. Specify fail behavior,
rule precedence and safe recovery; verify allowed and denied
paths remain within the declared policy or identify and correct
the observed breach. A controller is not required to sit on
every packet's forwarding path. A small deterministic local
model is enough; label it a model, not OpenFlow or production
SDN implementation. No privileged packet capture, hardware switch,
kernel network namespace, public test or remote controller is
mandatory.

Extend the existing architecture comparison with the relevant
network/transport/edge alternatives: static versus programmable
forwarding, HTTP/2 over TCP versus HTTP/3 over QUIC where
appropriate, and the existing local gateway versus CDN/edge
placement. Explain how their roles differ and may compose.
Compare latency under connection establishment, contention or
loss, failure/recovery behavior, policy isolation, trust,
protocol negotiation and interoperability, operating complexity
and cost, using actual AS4 measurements, local/model observations
and versioned standards/documentation. Where an HTTP version
or network technique was not actually exercised, label its
evidence as documented or modeled, not measured. Include a
plausible changed constraint that alters the preferred choice
or justifies retaining the simpler design. No additional
global CDN, HTTP/3 deployment, physical network or paid
service is required.

**Criteria addition:** The learner independently predicts and
verifies the relevant forwarding, subnet and allowed/denied
policy cases, distinguishes forwarding from gateway authorization
and identifies the actual or modeled evidence boundary.
A changed route/policy or control-plane fault has inspectable
before/after behavior and a verified correction or containment.
Actual local protocol/trust, admission and origin/gateway failure
evidence remains mandatory and cannot be replaced by a model.
The comparison distinguishes programmable forwarding, transport
and edge placement, evaluates latency, reliability, isolation
and interoperability under the same declared task, and states
unexecuted alternatives, assumptions and residual limits.
A simpler static configuration, ordinary transport or local
gateway can be the justified choice. No model, diagram or
local HTTP trace is presented as deployed SDN, measured
HTTP/3 or global CDN behavior. All preceding AS6 economic,
privacy, consistency, authorization and revisit criteria
remain mandatory.

**Evidence addition:** Extend the existing alternatives record
with prior preparation evidence references, topology and
route/subnet/policy matrix, independent expected path outcomes,
versioned executable model or local configuration, actual
executed traces and changed-policy before/after regression,
control/data-plane distinction and failure/recovery evidence,
references to real AS1/AS3/AS4/AS5 observations, comparative
network/transport/edge decision and evidence-provenance labels.
Retain the existing budget, threat and revisit record.
No additional summative submission.

Keep AS1–AS5 unchanged. AS7 continues to integrate accepted
evidence; update only its current predecessor references to
AS8, without duplicating the network preparation or comparison.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain existing gateway and CDN comparison | No added workload | Does not establish broader comparison or preparation | Reject |
| Require SYS4 or SEC4 for APP14 | Broader specialist preparation | Unnecessary cross-program prerequisite and role expansion | Reject |
| Require a real SDN fabric or physical network | Deployment experience | Privilege, hardware and accessibility burden | Reject as mandatory |
| Embed bounded preparation and comparison in APP14 | Relevant, inspectable evidence using existing task | Adds model and review effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

APP14 retains 13 modules, seven independently decidable assessments,
APP3 and APP7 direct prerequisites, elective classification,
draft status and 14–18-week duration. Two focused lessons raise
93 to 95 lessons. O18 raises seventeen to eighteen outcomes.
AS8 succeeds AS6. APP1, APP3, APP7, APP9, SYS and SEC source
contracts remain unchanged. No new graduation requirement.

Estimate 1–2 focused hours for network preparation and executable
path/policy exercise, 1–2 hours for the control/data-plane
comparison and decision, and 15–30 minutes for review. These
are unmeasured estimates, dependent on a supplied small reusable
model and the existing gateway evidence; calibrate independently.
The aim is evaluation of evolving techniques, not implementation
of a general packet simulator or production controller.

### Implementations

Existing course format and free local tools suffice. A small
deterministic executable model can be a supplied fixture, provided
the learner performs independent prediction, execution, defect
diagnosis and defense. No paid network or admin access. On separately
approved release update derived views and assessment identities.

### Evidence and status labels

O18 requires direct evidence in the successor contract.
Preserve provenance of actual network/HTTP observations,
executable model results, documented mechanisms and analytical
hypotheses. No claim of full specialist routing or SDN competence,
global performance or accredited readiness follows.

### Conformance

No global conformance rule changes. APP14 is elective and has
seven current assessment decisions. No additional entrance
exam or implicit specialist course requirement.

### Licensing and governance

No changes. Use synthetic fixtures and lawfully available
standards; operate only authorized disposable systems.

## 6. Compatibility and transition

AS8 materially succeeds AS6. Preserve original O1–O17 and
AS6 Work, Criteria and Evidence; update the completion declaration,
Module 13 and AS7 references to AS1–AS5 and AS8 plus AS7 for
completion. Historical AS6 decisions remain revision-bound;
governed equivalent evidence must establish O18. No release,
repin or status promotion follows automatically.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Hidden cross-program prerequisite | High | APP14-owned preparation with supplied worked fixture |
| Confusing gateway denial with forwarding | High | Separate packet-policy model and actual HTTP/SQL evidence |
| Unsafe or stale programmable rule | High | Independent expected flows, changed-policy failure and correction |
| Unsupported deployment claims | Material | Explicit observed/model/documented labels |
| Excess setup and learner effort | Material | Reuse existing task, bounded unprivileged model, no hardware |

## 8. Validation plan

After acceptance compare all original outcomes and AS6 clauses
against exact reviewed source. Verify O18 teaching and assessment
mapping, unchanged AS1–AS5, AS7 reference-only changes, seven
current identities, lesson sequence, unchanged metadata and core
contracts. Add regression checks for preparation and no hidden
prerequisite, path/segmentation, control/data-plane distinction,
actual local evidence, comparative dimensions and evidence labels.

Where feasible exercise a tiny deterministic supplied or local
model using overlapping prefixes, denied routes, controlled policy
change and stale-rule recovery. Record actual model execution
separately from real network behavior. Verify relevant APP
curriculum, regression, inventory, Markdown, links, public
boundaries and Toolkit/consumer checks. Independent academic
review should supply an unfamiliar path or trust constraint;
learner workload, resource feasibility and reviewer agreement
remain separate.

## 9. Open questions

Actual model availability, accessibility and workload require
independent calibration. Physical network experiments, production
SDN control planes, broader routing/security specialist scope and
other emerging networking technologies remain separate decisions.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/339#issuecomment-7341385120))
- **Decision date:** 2026-12-02
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish bounded network-policy preparation and evolving-technique evaluation within the existing APP14 elective without importing specialist prerequisites or weakening actual gateway evidence.
- **Conditions:** Preserve existing outcomes, assessments, elective prerequisites and free local access; independent academic and learner/reviewer feasibility remain separate. No release, repin or status promotion.
- **Implementation pull request:** [#340](https://github.com/0xbuffdev/open-engineering-education/pull/340), merged at `05ae1b199351bf9d9b96e6ca3c3c22177fd93ccd`. Applicable hosted and independent learner validation remain separate.
