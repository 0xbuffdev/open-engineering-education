# RFC 0009 — Shared security foundations in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [SEF maintenance #273](https://github.com/0xbuffdev/open-engineering-education/issues/273) (related scope review; not approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Establish observable common security competency through the existing SEF9 feature-planning, decision-record and code-review assessments. Add bounded threat modeling, authorization enforcement and cryptographic primitive selection. Keep the existing CSV-export project, standard-library-accessible local environment, eight required assessments and nine modules. Preserve every predecessor outcome and assessment obligation. Specialist security investigation and cryptographic engineering remain in SEC.

## 2. Problem

At [reviewed source 4d14b3e58921](https://github.com/0xbuffdev/open-engineering-education/tree/4d14b3e58921414a15df22249b5c31d1152adb1f), ordinary secure construction is already substantially represented. The question is whether every graduate must demonstrate a small threat model, an explicit authorization decision with negative evidence, and defensible cryptographic API selection. These are source-contract observations, not evidence of learner failure.

| Current owner | Established evidence | Remaining boundary |
| --- | --- | --- |
| [SEF2](../curriculum/SEF/SEF2.md), AS4/AS8 | Runtime validation, malformed data and preserved prior output | Retain; valid data shape is not authorization |
| [SEF5](../curriculum/SEF/SEF5.md), O9 | Secret hygiene, least-privilege CI and untrusted automation | Retain; workflow permissions are not a general application policy |
| [SEF6](../curriculum/SEF/SEF6.md), O7/O10/O11 | Bounded parsing and defined memory behavior | Retain safe implementation; no additional C attack exercise |
| [SEF7](../curriculum/SEF/SEF7.md), O5/O15, AS3/AS8 | Filesystem permission evidence and process isolation | Retain OS scope; do not confuse it with application-level actor/resource authorization |
| [SEF9](../curriculum/SEF/SEF9.md), O12/O13/O17/O19, AS1/AS2/AS3/AS6/AS8 | Acceptance planning, permission-bounded AI work, ethics, data lifecycle and review | Add ordinary non-AI threat, authorization and primitive-selection reasoning |
| [SEF10](../curriculum/SEF/SEF10.md) | Evidence-backed release authority, safe operation, privacy and prerequisite closure | Retain; do not re-assess all prior security work |
| [APP3](../curriculum/APP/APP3.md), O7/O13 | Server-side object/property/tenant authorization and API threat modeling | Retain real web/API depth |
| [SEC1](../curriculum/SEC/SEC1.md), O1–O6; [SEC2](../curriculum/SEC/SEC2.md), O3/O4/O9 | Authorized threat analysis, actual application failure investigation and repair | Retain specialist methods, changing-state cases and assurance depth |
| [SEC5](../curriculum/SEC/SEC5.md), O1–O9 | Cryptographic properties, randomness, authenticated encryption, password derivation, signatures and authenticated key agreement | Retain actual vetted-library implementation, misuse investigation and protocol depth |

The shared scope distinguishes security reasoning, basic secure construction and safe primitive/API selection. It does not imply comprehensive penetration testing, certification, or implementation of cryptographic algorithms.

## 3. Proposed change

### Threat model and security requirements

Add `SEF9-O21`:

> Construct a bounded threat model for an ordinary software feature, identifying assets, actors, trust boundaries, plausible harmful outcomes, protection goals and proportionate controls; derive independently testable security requirements and identify residual risk and decision authority.

Prepare O21 in Module 1 after user contexts and feature scope. Distinguish confidentiality, integrity and availability, threat versus vulnerability versus risk, and a trust boundary versus a data-flow arrow. Teach deriving a falsifiable allowed/denied requirement from a concrete harmful outcome. Separate these objectives if necessary rather than compressing them into an overloaded lesson.

Replace AS1 with successor `SEF9-AS9`, preserving all prior obligations and mappings. Extend the same feature plan with a compact actor/asset/trust-boundary table or diagram and at least two distinct plausible abuse or failure cases, including unauthorized disclosure or alteration and an availability or data-preservation concern. State assumptions, prioritized controls, independent expected allowed/denied behavior and a residual-risk owner/stop condition. Criteria require a coherent causal link from threat to control and test, not a generic checklist or invented consent. Evidence is an annotated addition to the existing acceptance matrix and tracked plan, with one reviewer-challenged case. Do not create a separate threat-model project.

### Authorization enforcement

Add `SEF9-O22`:

> Distinguish authentication, authorization and input validation; implement and independently test a small deny-by-default actor/action/resource authorization decision at an authoritative application boundary, verifying that rejected operations do not expose or change protected state.

Prepare O22 in Module 5 after permitted disclosure and before the existing data-handling exercises. Use a synthetic actor/resource/action table and a trusted in-process actor context, distinguishing an asserted identity from a verified identity. Do not introduce a login system, web server, credentials or account service.

Replace AS3 with successor `SEF9-AS10`, retaining the original CSV-patch review, three actionable comments, separate reviewer response and repair evidence. Extend the existing review with a small local export-policy fixture (which may be separate from production CLI behavior), requiring an authoritative decision before protected output or mutation. Use two synthetic actors with different resource permissions; independently derive allowed, wrong-owner/wrong-action, unknown/missing identity and malformed or unrecognized operation cases. Repair a supplied policy defect and demonstrate actual allowed output, rejected disclosure and preserved protected state. Input shape alone must not grant access; user-controlled owner or role fields are not trusted authority. Evidence is a compact policy table, source diff and before/after regression results linked to the existing review. This does not require a new application, authentication implementation or network service.

### Cryptographic primitive selection and key lifecycle

Add `SEF9-O23`:

> Select appropriate vetted cryptographic primitives and APIs for bounded confidentiality, integrity, authenticity and password-storage needs; explain trust, randomness, key/nonce handling and key lifecycle requirements, and demonstrate the limits of an integrity check using independently tested synthetic data.

Prepare O23 in Module 2 within existing engineering decision preparation. Distinguish encryption, authenticated encryption, unkeyed hashes, keyed MACs, digital signatures and salted password verifiers by their guarantees, and select supported APIs rather than invent algorithms. Prepare key generation/storage, distribution/trust, rotation, revocation and retirement as a separate objective; distinguish unique nonces from secret keys and test fixtures from production secrets. No mandated third-party library, real credentials, TLS deployment or complete cryptographic implementation.

Replace AS2 with successor `SEF9-AS11`. Preserve all three original decision records, supersession and review requirements. Integrate a short primitive-selection comparison into the existing security-related decision reasoning, or attach a compact decision table to the same review without another mandatory ADR. Compare appropriate protections for an accidentally corrupted file, an adversary who can replace both file and checksum, confidential records, authenticated messages, public verification and stored passwords. Use Python standard-library SHA-256 and HMAC-SHA-256 on fabricated bytes and an explicitly test-only key; independently verify at least one expected result using a published vector or separate oracle, then demonstrate changed bytes and wrong-key rejection using a safe comparison. Explain why an unkeyed digest alone cannot authenticate data against an active replacement adversary, why HMAC is not encryption or public signature verification, and why fast hashes are not adequate password verifiers. Select vetted authenticated-encryption, signature and password-hashing APIs conceptually; actual implementations remain specialist. Document intended key owner, generation/storage, access scope, replacement/revocation and retirement, and distinguish a local check from a production security guarantee. Reuse existing decision review; no new mandatory project or fourth ADR.

### Boundaries and sequencing

Keep SEF9's nine modules, eight required assessments, SEF5 prerequisite and existing project. O21/O22/O23 are separate competencies but each uses an existing preparation owner and summative investigation. Authorization teaching must precede its assessment regardless of assessment numbering; do not infer execution order from IDs. Preserve non-AI ethics/rights/privacy/accessibility requirements in AS8 without adding these three investigations to that already broad assessment. Keep SEF2/5/6/7/10 and APP/SEC contracts unchanged. Use only owned local synthetic cases; no external target, real secret, unauthorized access or offensive task.

## 4. Alternatives considered

| Alternative | Decision |
| --- | --- |
| Leave existing requirements unchanged | Reject: current evidence does not require all three distinct capabilities |
| Expand SEF9-AS8 or the graduation capstone | Reject: overloads an already integrated professional assessment and duplicates prerequisite evidence |
| Require SEC1/2/5 for every learner | Reject: inappropriate specialist breadth and additional prerequisite burden |
| Integrate small targeted evidence into planning, decisions and review | Preferred, subject to proportionate workload and independent review |

## 5. Impact assessment

SEF9 gains three outcomes and three successor assessment IDs, not additional assessments. Update its graduate description, preparation crosswalk, revision history and program totals from actual source. No course, module, prerequisite or mandatory service changes. Keep current workload ranges provisional and estimate incremental effort before merging. Preserve historical source-pinned completion and exports. Existing course status remains draft; no conformance, readiness, licensing or release change.

## 6. Compatibility and transition

Record AS1 → AS9, AS3 → AS10 and AS2 → AS11 explicitly. Preserve all prior Work, Criteria, Evidence and review obligations. Review current references and historical ranges separately; use fully qualified IDs in historical tables. Earlier evidence does not automatically establish the new outcomes. Reconcile catalog, existing academic regression tests, crosswalks and affected consumers before release adoption; do not repin or modify immutable history.

## 7. Risks and mitigations

- Excess assessment effort: use the same plan, review and decision artifacts, no fourth ADR or extra application; measure actual novice and reviewer time.
- False security confidence: require independent allowed/denied state oracles, distinguish claims from mechanisms, and disclose residual risks.
- Unsafe crypto examples: use documented standard APIs and public synthetic vectors, no custom primitives or real secrets; conceptual selection for advanced mechanisms.
- Scope escalation: keep all work local and authorized, and reserve adversarial application investigation and cryptographic protocol implementation for specialist programs.
- Regressions: inspect existing tests and all current references, verify prior obligations and source-derived counts, require full green regression results before merge.

## 8. Validation plan

Compare predecessor and successor contracts, teaching ownership, sequencing, catalog totals and cross-references. Execute bounded authorization fixture cases with independent expected output/state, including rejected identities and resource access. Verify standard hash/HMAC examples against an independent expected vector and changed-data/wrong-key cases. Record exact commands and limitations; no claim of cryptographic assurance or learner achievement. Check every historical-reference regression and preserve original negative-test strength. Run full repository current-curriculum, SEF integrity, inventory, links, Markdown, DCO and applicable Toolkit/consumer checks before merging implementation. Obtain independent academic/security review and actual learner/reviewer workload evidence before readiness decisions.

## 9. Open questions

Whether the additional small evidence fits current SEF9 planning and review effort, whether preparation should be split further by objective, and whether existing local fixtures support accessible independent verification without separate project scaffolding. Independent review and learner trials remain outstanding.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, recorded under delegated authority in [PR #302](https://github.com/0xbuffdev/open-engineering-education/pull/302#issuecomment-7315340816)
- **Rationale:** Establish observable shared security literacy in existing feature planning, decision and review evidence without specialist scope or additional projects.
- **Conditions:** Preserve predecessor obligations, counts, prerequisites, historical evidence and draft labels; require full regression validation, independent review and measured learner effort. No release or readiness promotion authorized.
- **Implementation pull request:** [PR #303](https://github.com/0xbuffdev/open-engineering-education/pull/303), merged at `57bc370dce6e8ce45b0be7df74a4f0b5ab397400`. Current-curriculum validation, SEF integrity, inventory, links, Markdown, public boundaries and DCO passed on the PR head; three Toolkit/consumer workflows were queued at inspection. Independent review and learner/workload evidence remain outstanding.
