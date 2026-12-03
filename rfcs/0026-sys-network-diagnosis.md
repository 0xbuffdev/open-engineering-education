# RFC 0026 — Service network diagnosis in SYS4

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-03
- **Last updated:** 2026-12-03
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contract only)

## 1. Summary

Strengthen the required network preparation and diagnostic evidence
for the existing SYS4 Linux networking course. Reuse SEF7's assessed
network foundations and one bounded service scenario to distinguish
name resolution, address selection, routing, socket connection,
authenticated transport and application protocol failures. Retain
the actual nonblocking Rust server and its loopback-only scope.

## 2. Problem

At the [reviewed source revision](https://github.com/0xbuffdev/open-engineering-education/commit/d28300b160c93483fdfcdf4471c701d7ba0fbefe),
[SEF7](../curriculum/SEF/SEF7.md) O17/AS10, introduced by
[RFC 0011](0011-sef-common-network-literacy.md), already establish
IPv4/IPv6 prefix and forwarding reasoning, TCP versus UDP and
separation of transport and application failures. This is assessed
preparation; no APP1 prerequisite or duplicate foundation is needed.

[SYS4](../curriculum/SYS/SYS4.md) O1/O8/O11 and Module 1 cover
addresses, bind identity, routes, interfaces, namespaces, DNS and
TLS boundaries. AS1 requires five socket/stream scenarios but only
one IPv4/IPv6/DNS **or** routing/namespace observation. Its trust
criteria distinguish reachability from identity but do not require
a diagnostic comparison of positive and negative authenticated
connections. AS5 permits a variable unfamiliar case, which cannot
establish each distinct network mechanism for every learner.
The real AS2–AS4 reactor and overload evidence remain essential;
a working TCP reactor does not prove name resolution, routing or
authenticated transport competence.

[APP1](../curriculum/APP/APP1.md) O2–O8 and AS1/AS2 own web-oriented
network, naming, delivery and HTTPS preparation.
[SEC4](../curriculum/SEC/SEC4.md) O1–O4/O7/O8/O12/O13 and AS1/AS3
own enforcement, DNS trust/policy and authenticated-transport
assurance, including actual local protection and proxy-trust tests.
SYS8 owns operational integration. Neither cross-program enrollment
nor duplicating these contracts is justified.

[RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) defines TCP
behavior; [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html)
and [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html)
distinguish negative DNS responses and resolution failures.
[RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) specifies
TLS service identity verification: a resolved address or reachable
endpoint alone is not proof of the intended identity.

## 3. Proposed change

### Outcome and prerequisite boundary

Retain O1–O13. Add:

- **SYS4-O14:** Independently diagnose a bounded service path across
  name resolution, address/route selection, socket establishment,
  authenticated transport and application framing using discriminating
  evidence; verify a corrected configuration or justified safe
  refusal and identify the limits of the observed or supplied evidence.

Map O14 in Module 1 and AS6, the material successor to AS1.

Preserve SYS2 and SYS3 as direct prerequisites, including completed
SEF through their existing closure. State explicitly that SEF7
O17/AS10 forwarding and local transport evidence is the starting
point. Do not require prior APP or SEC enrollment, external DNS,
privileged network configuration, public listeners or TLS
implementation in the assessed Rust reactor. The diagnostic exercise
uses a small independent fixture or authentic supplied records.
No system-wide trust-store change, real credential or paid service.

### Instructional preparation

Retain Module 1 lesson 1 and its prerequisite boundary, adding
explicit reference to SEF7 O17/AS10. Preserve all existing lessons
and instructional responsibilities. Extend lesson 4 to work a
destination/route/interface/namespace and expected listener
example with an independent route prediction; use supplied
route tables where local host inspection is unavailable.

Extend lesson 5 to trace the stub/resolver result, A/AAAA
selection, positive/negative response, TTL/cache state and an
unavailable resolver. Distinguish a nonexistent name, an absent
record, a resolution failure and an unreachable endpoint. Do not
treat resolver errors or stale cached answers as proof of
application failure. Use synthetic names and supplied trace or
owned local resolver fixture; no external queries are required.

Extend lesson 7 with service reference identity, certificate
chain/trust anchor, presented identity, validation result and
separate application authority. Compare a successful connection
with a reachable endpoint rejected for wrong service identity
or untrusted issuer. An executable local TLS fixture may use
a supplied local test CA or an equivalent freely available
tool; genuine supplied TLS diagnostic records with declared
trust and identity inputs are acceptable. Do not disable
certificate validation or alter the learner's trust store.

Add one focused Module 1 lesson after lesson 7:

**Diagnose the complete service path** — Begin with the intended
service name and expected response. Predict resolver/address
selection, next-hop/interface choice under the declared route
table, connection state, peer identity validation and protocol
result. Use a real owned loopback TCP listener with success
and connection refusal or bounded timeout; compare with
supplied or local DNS, route and TLS evidence. Change one
condition at a time, locate the first failed boundary,
choose a correction or safe refusal, and check that the
expected successful path and negative case remain distinct.
Label actual socket observations, supplied diagnostic records
and model predictions separately; neither loopback nor a
supplied trace proves physical forwarding or deployed TLS.

Extend formative feedback to include a changed resolver,
route or certificate identity case, with a prediction before
observation and an independent answer check.

### Assessment contract

AS6 succeeds AS1 (Network, Service-Path Diagnosis, TCP Stream
and Versioned Wire Contract). Retain all original AS1 outcomes
and Work, Criteria and Evidence clauses; add O14.

**Work addition:** Use one small service-path diagnostic
scenario with synthetic names, a documented expected
application result, declared resolver responses/cache state,
IPv4/IPv6 address candidates and route/interface/namespace
assumptions, intended port/listener and a TLS reference
identity/trust policy. Reuse SEF7 route/transport preparation
rather than rebuild a foundational network project.
Before inspecting evidence, derive the expected result at
each boundary. Exercise or independently interpret an A/AAAA
selection case, a negative name result and an unavailable
resolver or stale-answer case. Work a supplied or locally
observed routing/namespace case with an applicable route
and an absent or incorrect route; derive the chosen interface
and next hop where relevant, not actual packet delivery
from the table alone.

Demonstrate a real owned unprivileged loopback TCP connection
and successful known byte exchange, plus a controlled
connection refusal or bounded timeout. Use the existing
local transport fixture or a small supplied listener/client;
do not require a new server project. Compare the socket
outcomes with the resolver and route cases.

Use a supplied or locally executed authenticated-transport
diagnostic fixture with a validating client, intended
service reference identity and declared trust anchors.
Independently predict and check a successful verified
connection, wrong-name rejection and untrusted-issuer
rejection. Distinguish name resolution and endpoint
reachability from trust-chain and identity checks; no
certificate-validation bypass is permitted. Genuine
version-labeled supplied TLS diagnostics and resolver
records are acceptable when the inputs and outcomes
can be independently checked; label them as supplied,
not locally executed. A deterministic route fixture
must include explicit route/interface state and a changed
case with independently checkable expected results.
Static diagrams or undocumented conclusions alone are
insufficient. No real TLS certificate provisioning,
public DNS access or privileged route modification is
required. The AS2–AS4 server remains loopback-only
and unauthenticated.

Identify a changed resolver, route, socket or trust
condition, predict its failure boundary before inspection,
compare at least two plausible explanations, select a
minimal justified correction or safe refusal, then
verify the positive/negative outcomes against an
independent oracle. Where evidence is supplied, the
correction must be checked against a changed supplied
record or executable fixture, not invented execution.
Distinguish an authenticated connection from application
authorization and a malformed application frame. The
same diagnostic matrix supports the existing AS1
submission; no additional summative submission.

**Criteria addition:** The learner independently
predicts and checks DNS/address, routing/namespace,
actual local socket and authenticated-transport cases
with a documented expected result. Distinct observations
support the diagnosis of negative name resolution,
resolver failure or stale result, incorrect route,
connection refusal/timeout, wrong identity and untrusted
issuer. A successful name lookup does not imply a
reachable or authenticated peer; route selection does
not demonstrate packet delivery; TCP success does not
establish TLS or application authorization. Positive
and negative cases remain discriminable after the
correction or justified refusal. Evidence labels clearly
separate real loopback execution, locally observed
network or TLS behavior, supplied records and model
results. No claim of deployed network protection,
production TLS configuration, DNSSEC validation or
physical-link verification follows from this task.
Retain all original AS1 protocol, parser and trust
criteria and all AS2–AS5 required work.

**Evidence addition:** Include the existing SEF7
preparation reference, service path and independent
expected-outcome matrix, resolver/cache and route/
namespace inputs and decisions, actual loopback
connection/byte-exchange results, authenticated
transport reference identity, trust inputs and
positive/negative validation results with provenance,
changed-condition diagnosis and checked correction
or refusal, and a concise statement of observation
limits. Retain the original wire grammar, frame
oracles, stream histories and exposure policy.

Keep AS2–AS4 unchanged. AS5 remains the separate
unfamiliar-case assessment; update only its current
predecessor references and the list of independently
established outcomes to include O14. Update the
course overview, completion declaration, assessment
record/successor note and SYS catalog competency and
assessment references.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain AS1's single optional observation | No extra effort | Does not establish the distinct diagnostic boundaries | Reject |
| Require APP1 or SEC4 | Broader prior coverage | Unjustified cross-program prerequisite and duplicated assessment | Reject |
| Require a deployed TLS reactor and DNS infrastructure | Additional implementation experience | Changes SYS4 project scope and overlaps SEC specialist work | Reject |
| Embed a bounded diagnostic investigation in AS1's successor | Preserves real networking task and tests distinct failure boundaries | Adds fixture and review effort | Prefer |

## 5. Impact assessment

### Existing courses and programs

SYS4 retains nine modules, five required assessments,
14–18 weeks, draft status and SYS2/SYS3 direct prerequisites.
One additional lesson raises 58 to 59; O14 raises thirteen
outcomes to fourteen. AS6 materially succeeds AS1. SYS
retains ten courses and 51 assessments; outcomes rise from
132 to 133. All existing AS2–AS5 obligations, the actual
multi-client Rust reactor and the SEF, APP and SEC course
contracts are preserved. No specialist course is authorized.

Estimate 1–2 focused hours for diagnostic preparation and
comparative evidence, 1–2 hours for independent failure
analysis and recheck, and 15–30 minutes for feedback.
These estimates are unmeasured and depend on accessible
small reusable fixtures. Calibrate with learners.

### Implementations

Use existing course format and free tools. No new Toolkit
interface or release contract. Update the explicit SYS4
assessment identity expectations in the SYS consistency
tests while preserving other course checks. No new required
network service beyond the existing learner-owned server.

### Evidence and status labels

Material AS6 requirements are revision-specific; historical
AS1 evidence can be reused but does not automatically satisfy
O14. The course remains draft; actual learner feasibility
and independent assessment acceptance are separate.

### Conformance

No specification or conformance rule changes. Current
source consumers must preserve the revised assessment
identifier and criteria; immutable released revisions are
unchanged.

### Licensing and governance

No license or governance-policy change. Public steward
acceptance is required before implementing this material
course-contract amendment.

## 6. Compatibility and transition

Preserve the historical AS1 identifier and revision-bound
review. Current completion requires AS2–AS6, with AS6
retaining the original AS1 obligations and adding O14.
Update current references, the SYS catalog and tests,
without modifying prior assessments, prior releases or
other course requirements. Equivalent evidence must be
reviewed against the new contract. No release or repin.

## 7. Risks and mitigations

| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Treating DNS reachability as trust | High | Separate resolver, route, socket, identity and authority outcomes |
| Unavailable network privileges or tools | Material | Owned loopback plus checkable supplied route/DNS/TLS records |
| False local enforcement or TLS claims | High | Explicit provenance and evidence boundaries |
| Duplicating specialist assessments | Material | No new TLS server, resolver policy, or network enforcement implementation |
| Excess learner effort | Material | One scenario and reused existing fixture, calibrated workload |

## 8. Validation plan

After acceptance, compare original AS1 clauses and O1–O13
with the exact reviewed source. Verify O14 instructional
mapping, AS6 successor, preserved AS2–AS4 blocks, AS5
reference-only corrections, lesson order, count reconciliation,
prerequisites and current catalog references. Test the
mandatory distinct diagnostic cases and evidence boundaries
through targeted SYS consistency regressions. Run applicable
current curriculum, inventory, Markdown, links, public
boundaries, source-pinned export and consumer checks.

Before claiming technical resource feasibility, exercise a
small loopback socket fixture and verify the availability and
reproducibility of the selected DNS/route/TLS evidence,
including positive and negative trust inputs. Reviewers
should independently solve a changed service-path case and
check accessibility and actual learner effort; do not report
supplied or modeled evidence as locally observed execution.

## 9. Open questions

Accessible fixture availability, independent reviewer agreement
and learner workload remain unverified. Link-layer/wireless,
advanced routing, programmable networks, DNS security policy
and specialist transport assurance remain separate scope
decisions; no broad network engineering credential is implied.

## 10. Decision

- **Decision:** Accepted ([recorded steward decision](https://github.com/0xbuffdev/open-engineering-education/pull/346#issuecomment-7366226547))
- **Decision date:** 2026-12-03
- **Decision-maker:** OEE steward, through delegated authority
- **Rationale:** Establish distinct bounded service-path diagnostic evidence while reusing SEF7 preparation and preserving the real SYS4 reactor and SEC specialist boundaries.
- **Conditions:** Retain existing outcomes, assessment obligations, prerequisites and free local access; independent academic, fixture/resource and learner/reviewer validation remain separate. No release, repin or status promotion.
- **Implementation pull request:** [#347](https://github.com/0xbuffdev/open-engineering-education/pull/347), merged at `e1906045381cfa10943c4f8943eced1683349c4a`. Applicable hosted and independent learner validation remain separate.
