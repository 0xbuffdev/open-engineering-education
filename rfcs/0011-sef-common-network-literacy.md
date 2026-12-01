# RFC 0011 — Common network literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #270](https://github.com/0xbuffdev/open-engineering-education/issues/270) (related scope; not approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Establish observable shared network literacy in existing SEF7 network preparation and assessment. Require a small layered addressing and forwarding investigation and bounded comparison of TCP byte streams with UDP datagrams. Preserve actual TCP framing, reliability and existing application/systems/security specialist responsibilities. No new course, module, project, prerequisite or mandatory live network.

## 2. Problem

At [reviewed source c47d3969a5e2](https://github.com/0xbuffdev/open-engineering-education/tree/c47d3969a5e2d039b05598f7ba47df50c5bd94a8), the current contracts establish the following boundaries:

| Owner | Established evidence | Remaining boundary |
| --- | --- | --- |
| [SEF3](../curriculum/SEF/SEF3.md), O3/O4/O8/O11 | Shell, local processes, failures and platform reasoning | No explicit routing or transport comparison requirement |
| [SEF7](../curriculum/SEF/SEF7.md), O8/O9, AS5/AS6 | Actual single-peer TCP framing, partial I/O, errors and finite deadlines | Loopback TCP cannot demonstrate IP forwarding, prefix selection or UDP datagram semantics |
| [APP1](../curriculum/APP/APP1.md), O1–O8/O14 | Internet/Web, addressing and routing, TCP/UDP/QUIC, DNS, HTTP and TLS | Preserve complete network-to-browser investigations; not a prerequisite for shared foundations |
| [SYS4](../curriculum/SYS/SYS4.md), O1/O8/O13 | Service diagnosis with addressing, routing, DNS, namespaces and packet/stream evidence | Preserve actual scalable service and unfamiliar outage diagnosis |
| [SEC4](../curriculum/SEC/SEC4.md), O2/O4/O7/O12/O13 | Exposure, trust, network controls, authenticated transport and DNS assurance | Preserve actual authorized control and specialist assurance evidence |

The [CS2023 report](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm) includes layering, forwarding, routing and TCP/UDP socket interactions within networking foundations. [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) and [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) distinguish transport behavior and IP mechanisms. These sources justify foundational reasoning; they do not require every graduate to implement a network stack or a router. The missing explicit criteria are source observations, not measured learner failure.

## 3. Proposed change

Add `SEF7-O17`:

> Explain layered network communication by tracing link-local delivery, IP addressing and next-hop forwarding, transport endpoints and application messages; independently predict bounded IPv4/IPv6 prefix and routing decisions from supplied configurations, and demonstrate the distinction between TCP byte-stream and UDP datagram behavior using local evidence, while identifying what the observations cannot establish.

Prepare O17 in existing Module 5. Extend its title to cover foundational networking while retaining all nine original TCP lessons. Introduce separate focused instructional objectives before the existing TCP fixture where preparation is necessary, and compare UDP after TCP framing has been observed:

1. Layers and encapsulation: distinguish link-local frame delivery, IP packets, TCP segments or UDP datagrams and application records. Trace a supplied two-network path, separating end-to-end addresses from per-link next-hop delivery, with no address translation in the model. Do not treat loopback as proof of physical link traversal.
2. Addressing and prefixes: distinguish IPv4 and IPv6, prefix membership, loopback and ordinary interface addresses, and address versus transport port. Work a small supplied IPv4/IPv6 prefix case.
3. Forwarding and routing: choose the longest matching prefix in a supplied simplified route table with unambiguous next hops; distinguish directly connected, gateway, default and no-route cases. Explain that selecting a route is not proof of actual reachability or successful delivery. No requirement to change host routes or run a routing daemon.
4. UDP versus TCP: use small owned loopback datagrams and the already required TCP fixture to observe datagram boundaries versus stream semantics, compare delivery/ordering guarantees, and distinguish a receive timeout from proof of remote failure or network packet loss. Explain the transport choice for an unfamiliar bounded application without prescribing a universal winner.

Replace `SEF7-AS5` with successor `SEF7-AS10`. Preserve every predecessor outcome mapping and all original TCP Work, Criteria and Evidence, including network-order framing, partial reads/writes, malformed/oversized input, refusal, deadline and cleanup. Add O17 and a compact related evidence investigation:

- Annotate a supplied packet/path model and independently derive at least one IPv4 and IPv6 prefix decision, with a more-specific route, directly connected path, default route and an explicit no-route case (separate tables may be used). Explain each selected next hop, the distinction between network and transport addresses and evidence limitations. Do not require live routing, network administration, packet capture or proprietary software.
- In the existing local C11/POSIX environment, send two distinct nonempty UDP datagrams to an owned loopback socket with an available port and adequate receive buffer. Observe individual datagram payloads and sender endpoint, with independently specified expected values; use finite deadlines and close owned sockets. Observe a bounded receive when no further datagram is sent. Do not interpret this timeout as evidence of actual loss or prove delivery or ordering guarantees from a successful local run. Keep existing actual TCP framing tests and compare their byte-stream observations; UDP is not a second application project.
- Distinguish a supplied routing failure, transport endpoint or timeout failure, and an application framing/validation failure; state which evidence supports each classification. Correct a seeded mistaken prediction or transport assumption and verify the corrected result. No DNS server, HTTP implementation, TLS configuration, network stack or externally hosted service is required.

Evidence is the annotated path and route table with independently checked predictions, the compact loopback fixture and actual payload/endpoint/timeout results, a comparison with the existing TCP evidence, and the repaired prediction or assumption. Preserve the loopback-only boundary, unprivileged environment and all independent review requirements. A supplied route model is not a trace of a real router; any optional actual observation must be labeled separately.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Leave current TCP-only evidence unchanged | No additional effort | Does not assess network-layer reasoning or datagram behavior | Reject |
| Require APP1 for every learner | Broad Internet/Web depth | Changes shared prerequisites and duplicates role-specific teaching | Reject |
| Require router configuration or a complete network course | More infrastructure depth | Adds privileged or resource-heavy work outside shared scope | Reject |
| Extend existing SEF7 network preparation and AS5 | Direct bounded evidence without a new course or project | Adds modest study and review effort requiring measurement | Preferred |

## 5. Impact assessment

One new outcome and one successor assessment ID; retain seven modules, seven required assessments, existing prerequisites, the local C11/POSIX environment and draft status. Update SEF7 scope, module and assessment mappings, history, catalog and affected regression checks. Preserve APP1, SYS4 and SEC4 contracts. No licensing, governance, conformance-rule, public release or mandatory dependency change. Consumer adoption of a new immutable curriculum revision remains a separate decision.

## 6. Compatibility and transition

Record AS5 → AS10 explicitly. Preserve all original outcome statements and other assessment IDs and obligations, including RFC 0008 and RFC 0010 changes. Check current references separately from historical records. Historical evidence stays pinned and cannot establish O17 automatically. Recount source totals and update regression checks without weakening earlier preservation tests. Do not modify historical exports or add a compatibility reader.

## 7. Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Equating loopback with real network routing | False evidence | Use labeled supplied path/route cases; distinguish observed socket behavior |
| Inferring reliable UDP delivery from successful local sends | Incorrect transport claim | Compare specified guarantees, timeouts and actual payloads separately |
| Expanding toward specialist network administration | Scope and access burden | No privileged operations, external services or mandatory captures |
| Congested network module | Increased cognitive load | Separate path, prefix, forwarding and transport objectives; assess actual workload |
| Regressions in earlier contracts | Broken completion mapping | Exact predecessor checks, source recount and full hosted validation |

## 8. Validation plan

Verify all predecessor outcomes and complete assessment blocks, preparation order, exact current/historical references and source totals. Add positive and negative outcome-mapping tests; retain prior RFC regressions. Run full current-curriculum, SEF integrity, inventory, links, Markdown, DCO and applicable Toolkit/consumer checks before implementation merge.

A preliminary isolated Python standard-library probe was executed in the authoring runtime: a supplied IPv4 route table with overlapping prefixes returned the independently specified on-link, less-specific gateway, more-specific gateway and no-route decisions for four documentation addresses. Two UDP loopback datagrams containing 2 and 4 bytes were received intact, with the actual sender endpoint verified; a further receive with a one-second timeout raised a timeout. This is a bounded technical probe using Python, not completion of the proposed C11/POSIX assessment, actual IP forwarding or learner evidence. Subsequent isolated checks in the authoring runtime passed seven supplied IPv4/IPv6 route cases (on-link, more-specific, default and no-route) using Python ipaddress. GCC 14.2.0 compiled a C11 loopback UDP fixture with `-Wall -Wextra -Wpedantic -Werror`; under a five-second enclosing timeout it observed distinct 2- and 4-byte datagrams with verified sender endpoint, a 250 ms idle poll timeout and successful closure of both sockets. This tests bounded mechanisms only; no actual IP forwarding, full TCP assessment or learner evidence is claimed. Record measured learner and reviewer effort separately from estimates before readiness decisions.

## 9. Open questions

Whether the added preparation and small fixture fit SEF7's cumulative provisional workload, and whether actual learner environments support local UDP reliably. Independent academic review and genuine learner evidence remain outstanding. Do not infer accessibility from one runtime.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/306#issuecomment-7316161652)
- **Rationale:** Establish shared networking literacy in existing SEF7 while preserving TCP, concurrency, machine-memory and specialist obligations.
- **Conditions:** Separate reviewed implementation, exact predecessor/reference preservation and full current-curriculum and applicable hosted checks before merge. Independent review and actual learner/reviewer workload remain outstanding; no release, repin, promotion or audit closure authorized.
- **Implementation pull request:** [PR #307](https://github.com/0xbuffdev/open-engineering-education/pull/307), merged at `4c3a1d82ec6d01942a1271ab4f77a11ab276b5c8`. Current-curriculum, SEF integrity, inventory, Markdown, links, publication boundaries and DCO passed on the PR head; three Toolkit/consumer workflows were queued at inspection. Independent academic and learner validation remain outstanding.
