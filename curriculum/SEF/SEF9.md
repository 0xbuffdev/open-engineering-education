# SEF9 — Professional Workflow & AI-Assisted Engineering

**Program:** SEF — Software Engineering Foundations
**Type:** `course`
**Prerequisites:** [SEF5](SEF5.md)
**Duration:** 10–12 weeks
**Status:** `draft`
**Specification:** `v0.2.0`
**Expected workload:** 10–15 focused hours/week (provisional; calibrate with learner evidence)

> [Software Engineering Foundations](README.md) · [OEE curriculum](../README.md) · [Course format](../../spec/course-format.md)

## Overview

Learn how engineering teams turn requests into software changes that others can review and verify, **with or without AI tools**. Write user stories and measurable acceptance criteria, manage dependencies and preserve decisions. Evaluate ethical obligations and possible harm. Handle software licensing and confidential data responsibly, and communicate risk and change accessibly.

Model security threats, enforce local authorization, select appropriate cryptographic protections and review focused patches. Use coding assistants as **constrained sources of proposals**; implementation, tests and acceptance remain the learner's responsibility. Demonstrate professional judgment and ownership independently of any assistant.

**SEF5 is the only formal prerequisite.** SEF5 already establishes concrete module boundaries, dependency direction, interface contracts, quality evidence and accessible code review. SEF9 builds on that verified foundation to teach requirements, issue/decision tracking, change governance, responsible AI assistance and release communication, rather than silently treating software-design principles as unassessed new SEF9 entry requirements. [SEF4](SEF4.md) is recommended preparation, not an entry requirement. The reference project is the SEF5 tested command-line task manager or a comparable learner-owned Python 3.11+ program. A CSV-export improvement for synthetic task data provides a common example across modules, but an equivalent fully reproducible local feature can satisfy the same published criteria.

All required tasks can be completed offline using a disposable local Git repository, Python's standard library and versioned Markdown or JSON issue/board/PR artifacts. Hosted trackers and live assistants are optional. For AI-related work, use either an accessible assistant **or an authentic instructor-supplied recorded assistant proposal**; mark recorded and interactive usage accurately, including actual tools and models if known. Do not invent transcripts, prompts, tool calls, tests or live reviews. The learner must inspect, test and repair the suggested change independently. A peer or designated independent reviewer must reproduce the final feature and offer substantive feedback, even when collaboration artifacts are stored locally.

Instruction is derived from actual professional decisions: stakeholder acceptance; traceable work and engineering decisions; lifecycle and configuration reasoning; ethical judgment; licensing and provenance; privacy stewardship; accessible, evidence-based review; common AI mechanisms and justified use; authorized and attributable AI proposals; independent verification and repair of proposed code; and one genuine feature handoff. The **eight published summative assessments** cover twenty-nine outcomes using one synthetic CSV feature and a documented scenario. AS17 retains the four distinct non-AI professional obligations and resource reasoning while adding human-centered task evaluation; AS15 assesses common AI literacy, and AS16 assesses versioned standards and evidence alongside focused review. First taught mechanisms are not repeated as disconnected introductions, and no module or lesson count is prescribed. This does not create another capstone, a per-module quiz/lab quota, a paid account or a requirement to publish personal data.

The provisional allocation increases from six to **10–12 weeks** at 10–15 focused hours/week (roughly 100–180 hours, before remediation). This estimate recognizes the added professional practice and real independent review; it is not observed learner-time calibration.

RFC 0009 adds a provisional 7–10 hours of focused study and practice and 3–5 hours of evidence preparation across the existing investigations.

RFC 0012 adds a provisional 3–5 hours of study/practice and 1–2 hours of evidence preparation, with 30–60 minutes of reviewer effort within the existing delivery investigation.

RFC 0013 adds provisional 4–7 hours of study/practice and 2–3 hours of evidence/analysis, including estimate reconciliation during delivery, and 30–60 minutes of reviewer effort.

RFC 0014 adds provisional 3–5 hours of preparation/practice and 1–2 hours of evidence and explanation, with 20–40 minutes additional reviewer effort in the existing proposal review.

RFC 0017 adds a provisional 1–2 hours of source interpretation and practice and 1–2 hours of integrated evidence, plus 15–30 minutes of reviewer effort.

RFC 0018 adds a provisional 1–2 hours of preparation/practice and 1–2 hours of integrated evidence, plus 15–30 minutes of reviewer effort; reuse the same task and reader.

These cumulative increments are unmeasured and the existing duration is not presumed sufficient. Course status remains `draft`.

**Practice materials:** Learners or instructors prepare a synthetic stakeholder brief, a deliberately defective CSV exporter with independently written failing tests, a genuine and attributable assistant proposal, an untrusted repository-text example, a lawful documented classical AI case and supplied prefit predictor with separate synthetic evaluation cases, and a professional dilemma. Use a disposable local repository and synthetic data. These materials support practice, but they are not completed learner work or a substitute for genuine independent review. Record the provenance of any assistant proposal: do not invent an AI conversation, model execution, test result or reviewer approval.

Optional professional reference material includes the [ACM Code of Ethics](https://www.acm.org/code-of-ethics), [SPDX handling of license identifiers and expressions](https://spdx.dev/learn/handling-license-info/), [NIST Privacy Framework](https://www.nist.gov/privacy-framework), and [W3C WCAG2ICT accessibility guidance for non-web software and documents](https://www.w3.org/TR/wcag2ict-22/). Such standards provide reasoning tools, **not** a claim that a license is legally cleared, a jurisdiction's privacy law is satisfied or a product has passed an accessibility certification.

## Learning outcomes

- **SEF9-O1:** Translate a stakeholder need into clear user stories that identify users, capabilities, value, assumptions, and bounded delivery scope without prematurely prescribing an implementation.
- **SEF9-O2:** Publish observable acceptance scenarios, failure cases, requirement-to-test links, and a definition of done that distinguishes business behavior from engineering process.
- **SEF9-O3:** Decompose a feature into traceable issues, dependencies, owners, labels, milestone and review artifacts in a locally reproducible or hosted tracking system.
- **SEF9-O4:** Maintain honest work-item states, resolve blocked tasks and scope changes, and distinguish board status from acceptance and independently verified completion.
- **SEF9-O5:** Write and maintain engineering decision records with context, alternatives, drivers, consequences, evidence, status and explicit supersession links.
- **SEF9-O6:** Review a focused change against a published standard, reproduce a substantive defect, and provide specific, respectful, actionable comments supported by evidence.
- **SEF9-O7:** Prepare a reviewable change description and respond to reviewer findings with bounded revisions, regression tests, and an inspectable resolution record.
- **SEF9-O8:** Describe AI coding-assistant context, model/tool limitations, permissible actions, and an explore-plan-implement-verify workflow governed by explicit human authorization.
- **SEF9-O9:** Use or critically evaluate an authentic, attributable AI coding proposal under a written plan, identifying the context provided and actions actually permitted or performed.
- **SEF9-O10:** Verify assistant-suggested code independently against written tests, diff review and failure scenarios, correcting substantive errors rather than accepting claimed success.
- **SEF9-O11:** Identify privacy, copyright/licensing, disclosure and provenance risks in assistant-supported work and accurately state unknowns without fabricating permission or attribution.
- **SEF9-O12:** Distinguish authorized task instructions from untrusted repository content and reject prompt-injection attempts, impersonated authority and unsupported tool directives.
- **SEF9-O13:** Enforce limited file, dependency, command, credential and network permissions; verify that untrusted suggestions do not disable checks or expand scope.
- **SEF9-O14:** Implement a bounded, tested CLI feature with correct normal/negative behavior, preserved existing data, and traceability from request through implementation and verification.
- **SEF9-O15:** Explain, modify, and test a reviewer-chosen implementation detail without using the assistant, demonstrating personal ownership of final engineering decisions.
- **SEF9-O16:** Deliver an independently reproducible, reviewed feature and technical defense with reliable artifact history, truthful AI-use evidence, and resolved acceptance criteria.
- **SEF9-O17:** Recognize ethical and professional obligations independent of AI use, evaluate foreseeable harm, fairness, competence, honesty and conflicting stakeholder instructions, and document an evidence-based risk decision, escalation and mitigation without fabricating approval.
- **SEF9-O18:** Evaluate software and content provenance and licensing in a proposed change, distinguish copyright from permission, identify actual license evidence and attribution/notice obligations, and withhold or replace material whose redistribution rights or compatibility cannot be established.
- **SEF9-O19:** Apply privacy and confidentiality principles to a software feature through a bounded data inventory and lifecycle, data minimization, retention/deletion controls, safe logs, least exposure and a documented response to a proposed unauthorized disclosure.
- **SEF9-O20:** Prepare and evaluate inclusive, accessible engineering communication and CLI/review artifacts with navigable text, meaningful error/status descriptions, non-color-only information, respectful actionable feedback and a candid stakeholder handoff that conveys risks and limitations.
- **SEF9-O21:** Construct a bounded threat model for an ordinary software feature, identifying assets, actors, trust boundaries, plausible harmful outcomes, protection goals and proportionate controls; derive independently testable security requirements and identify residual risk and decision authority.
- **SEF9-O22:** Distinguish authentication, authorization and input validation; implement and independently test a small deny-by-default actor/action/resource authorization decision at an authoritative application boundary, verifying that rejected operations do not expose or change protected state.
- **SEF9-O23:** Select appropriate vetted cryptographic primitives and APIs for bounded confidentiality, integrity, authenticity and password-storage needs; explain trust, randomness, key/nonce handling and key lifecycle requirements, and demonstrate the limits of an integrity check using independently tested synthetic data.
- **SEF9-O24:** Plan and verify a bounded software feature across development, verification, delivery, support, update, rollback and retirement; distinguish build-time and runtime configuration, justify environment-specific settings and precedence, and demonstrate a safe configuration change, invalid-setting failure and restoration with independently checked evidence.

- **SEF9-O25:** Compare plausible software delivery processes for a bounded feature, justify an accountable ownership and handoff arrangement, estimate work with explicit assumptions and uncertainty, then compare actual effort and changed constraints against the initial estimate and revise the remaining plan without confusing elapsed time or board status with verified completion.
- **SEF9-O26:** Evaluate a bounded software decision using an independently checked resource indicator, a transparent cost or resource-use model with units and assumptions, and a justified mitigation or trade-off; distinguish measured software behavior from modeled economic, energy and environmental consequences and state the evidence required for stronger claims.

- **SEF9-O27:** Distinguish explicitly specified software behavior, classical AI reasoning, learned prediction and generative systems using their mechanism, data dependence, outputs and limits; interpret a bounded independently checked comparison, identify generalization and unsupported-output risks, and justify when to use, verify, constrain or decline AI with accountable human oversight.
- **SEF9-O28:** Interpret a bounded versioned technical specification or standard and supporting implementation documentation, identify their authority, applicability, requirement levels and exceptions, derive independently verifiable acceptance conditions, and justify a limited engineering claim or qualified hold decision using observed evidence without implying untested conformance.

- **SEF9-O29:** Evaluate a representative software task against an explicitly described user context and access barrier, compare a feasible mitigation with the original behavior using independently checkable task and recovery evidence, and justify a bounded revision or hold decision while distinguishing observed behavior, participant evidence, assumptions and unresolved usability limitations.

## Modules

### Module 1 — Stakeholder Needs, Acceptance and Independent Evidence

#### Outcomes

- SEF9-O1
- SEF9-O2
- SEF9-O21

#### Lessons

1. **Professional delivery begins with a real need** — Use the SEF5 tested CLI as the starting point, distinguish the user's desired CSV export from a prescribed interface, and identify where the resulting evidence will be examined by another engineer.
2. **Users, stakeholders and underserved cases** — Identify at least two user contexts and affected people, including users who cannot rely on a visual review tool or whose records might be exposed by an export.
3. **Outcome-oriented user stories** — Write statements of user, capability and value without silently choosing a particular UI or implementation, and mark uncertain assumptions for actual stakeholder clarification.
4. **Separate outcomes from implementation constraints** — Translate the request into a documented permitted scope and distinguish genuine user-visible behavior from an internal task, Git action or preferred library.
5. **Assets, actors and trust boundaries** — Model the synthetic feature's assets, actors, authority changes and data flows; distinguish confidentiality, integrity and availability, and identify threats, vulnerabilities and harmful consequences without equating a diagram with a security guarantee.
6. **Threats into testable security requirements** — Prioritize plausible abuse and failure cases, derive independently expected allowed and denied behavior and protection goals, and record proportionate controls, residual risk, accountable owner and stop conditions.
7. **Acceptance for correct CSV and empty state** — Specify observable output bytes, headers, quoting, embedded commas/quotes/newlines and empty-dataset behavior with independently derived expected results.
8. **Failure acceptance and noncorruption** — Specify invalid destination, malformed input, write failure and preservation of existing valid output, including exit/status expectations that can be falsified.
9. **Definition of done versus feature acceptance** — Distinguish confirmed behavior from review, documentation and quality-gate process obligations. A completed checklist or issue status is not a substitute for passing criteria.
10. **An ambiguous requirement challenged and revised** — Have another reader question a genuine unknown, write the clarification and connect the updated acceptance criterion to a negative test without inventing stakeholder approval.

*Optional practice:* Draft two CSV export user stories and an acceptance matrix for empty input, embedded quotes and an invalid output path; independently derive the output bytes.

### Module 2 — Traceable Work, Dependencies and Decision History

#### Outcomes

- SEF9-O2
- SEF9-O3
- SEF9-O4
- SEF9-O5
- SEF9-O23
- SEF9-O24
- SEF9-O25

#### Lessons

1. **Repository and contribution contract** — Create a readable local Markdown/JSON issue board and README for the learner-owned CLI, assigning stable IDs that are independently traceable to source and test revisions.
2. **Decompose one bounded change** — Split the feature into linked implementation, test, documentation and review work only where dependencies or observable handoffs genuinely require separate tasks.
3. **Meaningful states and accountable owners** — Distinguish not-started, blocked, in-review and verified states, assign responsible owners honestly and prevent a board move from impersonating independently accepted behavior.
4. **Dependencies and a justified milestone** — Record an actual blocker, order the prerequisite tasks and explain a milestone boundary without multiplying epics or tickets to satisfy a template.
5. **Scope change without rewriting history** — Record a new stakeholder constraint, update impacted issues and acceptance links, and preserve the earlier scope and rationale in version history.
6. **Decision records worth keeping** — Choose a material serializer or error-handling decision and document context, affected user behavior, realistic alternatives and the drivers that distinguish them.
7. **Consequences and observable decision checks** — Link a choice to actual fixtures, the failure it avoids, measurable trade-offs and unresolved constraints, rather than treating an ADR as a generic design essay.
8. **Choose cryptographic protections by property** — Compare encryption, authenticated encryption, unkeyed hashes, keyed MACs, digital signatures and salted password verifiers for specific protection and trust needs; select vetted APIs and reject unsupported guarantees or custom primitives.
9. **Integrity and authentication with synthetic bytes** — Use standard-library SHA-256 and HMAC-SHA-256 with a test-only key, an independent expected result and safe comparison; check changed data and wrong-key cases and explain why replacing a file and its unkeyed digest defeats unauthenticated integrity claims.
10. **Keys, randomness and lifecycle decisions** — Distinguish secret keys, public verification keys and per-key nonce requirements; document secure generation, access and storage, trusted distribution, rotation, revocation and retirement, separating deterministic test fixtures from production secrets.
11. **Supersession and contradictory evidence** — Preserve an earlier accepted record while explicitly superseding it with new evidence; maintain reviewable old/new statuses and links instead of retroactive silent edits.
12. **Independent rationale reconstruction** — Ask a reader to reconstruct a decision and challenge a missing counterexample, record the actual response and make a bounded revision tied to an issue and test.

13. **Software lifecycle and responsible transitions** — Plan development, verification, delivery/hold, support ownership, versioned updates, rollback versus data restoration and retirement using decision criteria and evidence; distinguish modeled actions from executed actions.
14. **Build/run settings and environment decisions** — Identify build-time versus runtime configuration, including no build stage where appropriate; document defaults, precedence, supported dependencies, non-sensitive environment differences and configuration versus secrets. Predict a bounded configuration change, rejection and restoration before execution.

15. **Compare delivery processes under constraints** — Compare staged verification and incremental feedback on the same feature; select an approach based on dependencies, uncertainty, risk and reviewer availability rather than prescribed ceremonies.
16. **Estimate and revise actual effort** — Estimate meaningful tasks in ranges before work, state assumptions, distinguish active effort from waiting and rework, then preserve observations and revise the remaining or next bounded task forecast.
17. **Organizational responsibility and decision authority** — Compare small-team and independent-study responsibilities for request, implementation, review and support; distinguish accountable handoff and actual approval authority, with an explicit escalation or stop condition when authority is absent.

*Optional practice:* Plan three linked decisions for the same CSV feature: serializer, invalid-output policy and a later superseding decision triggered by a failing fixture.

### Module 3 — Professional Responsibility, Foreseeable Harm and Escalation

#### Outcomes

- SEF9-O4
- SEF9-O17
- SEF9-O26

#### Lessons

1. **Ethical duty exists without AI** — Apply responsibility, honesty, competence, confidentiality and fair treatment to handwritten code as well as assistant-suggested changes; distinguish personal judgment from claimed organizational authorization.
2. **Affected people and concrete harm** — Map a CSV loss/overwrite failure, raw-log disclosure and unusable error reporting to users, severity and plausible consequences instead of asserting abstract policy compliance.
3. **Evidence, uncertainty and competing pressures** — Separate observed failing tests and verified facts from uncertain requirements, organizational constraints and the interests of people who bear the consequences.
4. **Resource indicators, cost and environmental limits** — Compare equivalent useful workloads and verified correctness, observe a local resource indicator with units and boundary, model a cost or resource consequence with explicit assumptions, and explain why time, bytes and counts alone cannot establish electrical energy or emissions.
5. **Proportionate risk and alternatives** — Evaluate a release hold, limited mitigation, safe rollback or reduced scope, explicitly stating what remains untested and why risk cannot be erased by a green status badge.
6. **Responding to pressure to bypass a gate** — Write a factual response to a manager asking to ship with known data loss, define a stop/mitigation/escalation route and avoid claiming an approver consented when they did not.
7. **Inclusive impacts and conflicts of interest** — Identify whose needs are absent, accessibility barriers and a conflict that could bias a reviewer; communicate disagreement respectfully with evidence.
8. **Incident recognition versus hypothetical risk** — Distinguish an observed disclosure from a possible threat, document immediate non-invasive containment options and route actual response through the organization's authorized process.
9. **Traceable professional decision and follow-up** — Record an owner, next check, open uncertainty and defensible decision that can be revisited independently, without creating fictitious approval or a second application.

*Optional practice:* Use the fully synthetic professional case to write a documented stop/go risk decision and a concrete safe alternative that addresses the failed data-preservation test.

### Module 4 — Copyright, Licensing and Evidence of Permission

#### Outcomes

- SEF9-O5
- SEF9-O11
- SEF9-O18

#### Lessons

1. **Copyright is not redistribution permission** — Distinguish author/owner, publication, copyright and an actual license grant, and explain why an online snippet or assistant output is not automatically permitted for copying.
2. **A source and dependency inventory** — Record file or package origin, source revision, retrieved license evidence, intended use and distribution destination for a proposed imported CSV helper.
3. **SPDX expressions and their actual scope** — Interpret a real SPDX identifier and simple AND/OR/WITH expression, distinguishing a label from retrieved permission and a project license from file-level exceptions.
4. **Obligations and incomplete rights** — Identify relevant notice, attribution, modified-source or redistribution conditions only when evidence supports them, marking legal interpretation and missing texts as unresolved.
5. **Use boundary and potential conflict** — Distinguish private experiment, copied code, linked dependency and redistributed artifact, and identify an apparent incompatibility without claiming lawyer-certified clearance.
6. **Unverified source and assistant provenance** — Assess code from an unattributed snippet, a recorded assistant proposal or a real repository, documenting what actual creator, model, license and permission facts are known.
7. **Quarantine, replace or seek authority** — Reject an uncertain dependency or fragment, select a documented original/appropriately licensed alternative or request authorized review rather than fabricating permission.
8. **Source-rights review and handoff** — Include the verified source/notice inventory and open questions in the focused review/release evidence; ensure a dependency does not enter the final diff unnoticed.

*Optional practice:* Inspect a sample package with absent or conflicting license evidence and write the minimum documentation needed before approving its distribution.

### Module 5 — Privacy, Confidentiality and Controlled Data Lifecycles

#### Outcomes

- SEF9-O2
- SEF9-O11
- SEF9-O19
- SEF9-O22

#### Lessons

1. **Data map and purpose before export** — Trace task fields, CSV output, temporary files, logs, review artifacts and potential external assistant contexts, recognizing quasi-identifiers as well as explicit names.
2. **Minimization and permitted disclosure** — Select only needed fields and distinguish authorization to read local task data from authorization to publish it in a ticket, screenshot or assistant prompt.
3. **Identity, permission and validated input** — Distinguish an asserted identity from a trusted in-process actor context, input shape from authority, and actor/action/resource policy from user-supplied owner or role fields. Derive a deny-by-default policy table.
4. **Authoritative authorization and negative evidence** — Implement the policy before protected output or mutation in a bounded local export fixture; compare independently predicted allowed and denied outcomes, including missing actors, wrong ownership/action and invalid operations, and verify protected state and disclosure boundaries.
5. **Actual policy, legal and organizational boundaries** — Identify who is authorized to decide collection, use and disclosure; record unknown contractual/jurisdictional requirements rather than inventing consent or universal compliance.
6. **Fully synthetic fixtures and safe reports** — Use reproducible invented records, redacted error messages and no private credentials; show why a purportedly anonymized sample might still identify someone.
7. **Failure-safe output and temporary state** — Specify invalid destination, partial write, old-file preservation and cleanup policies; verify a failed CSV export cannot publish incomplete records or corrupt existing valid output.
8. **Retention, access and disposal decisions** — Document intended recipients, storage duration, temporary output ownership and deletion/cleanup criteria, without claiming deletion guarantees the runtime cannot establish.
9. **Potential incident and accountable hold** — Respond to a request to paste protected records into a public review channel, keep the unsafe action blocked and identify the actual authorized disclosure/escalation path.
10. **Independent privacy failure check** — Run a controlled negative fixture that checks redacted logging, preserved prior output and lack of unintended extra exported fields, recording exact results and remaining limits.

*Optional practice:* Trace a synthetic CSV record from input through output and diagnostic log; mark which copies may be retained and which disclosure paths are prohibited.

### Module 6 — Accessible Engineering Communication and Evidence-Based Review

#### Outcomes

- SEF9-O6
- SEF9-O7
- SEF9-O16
- SEF9-O20
- SEF9-O28
- SEF9-O29

#### Lessons

1. **Real audiences and document purposes** — Distinguish a user release note, maintainer review, stakeholder risk update and incident/escalation message, with the decisions and evidence each reader needs.
2. **Navigable text as the reference format** — Write semantic Markdown headings, meaningful links, ordered commands, file locations and text explanations, making a hosted issue board or screenshot strictly optional.
3. **Accessibility beyond visual status colors** — Communicate severity, failure, progress and correction in words; provide a text equivalent to any diagram and acknowledge that text-first work is not automatically formally WCAG-compliant.
4. **Usable CLI help and public failure messages** — Check argument help, stable error/status explanation, reproducible commands and output format descriptions against unfamiliar keyboard/assistive-technology reader needs.
5. **Task-based evaluation under access constraints** — Select a representative task and observable completion/recovery conditions; compare current behavior and one feasible alternative under an explicit device, language, connectivity or other access constraint; distinguish a synthetic walkthrough, actual observed interaction, automated behavior checks and representative user evidence.
6. **Review standard and focused patch** — Apply a published correctness, safety, testability, maintainability and scope checklist to an actual small CSV diff instead of relying on an impression of code quality.
7. **Versioned specifications and source authority** — Identify the issuing body, publication category/status, applicable edition or revision, section and relevant updates or errata. Distinguish normative requirements, recommendations, permissions, informative descriptions and implementation documentation using the source's own conventions; explain why implementation documentation or observed behavior cannot override a binding requirement without a permitted exception.
8. **Applicable requirements and bounded verification evidence** — Apply the stated project profile to a synthetic CSV example; identify one permitted alternative or non-applicable clause, derive expected behavior before executing the fixture, and distinguish an observed test result from a universal compliance claim. No prerequisite on parallel systems courses or formal certification.
9. **Reproduce a substantive defect independently** — Use a hand-derived quoting/newline or preservation fixture to collect source location, before-fix exit status and expected/observed bytes.
10. **Actionable comments without personal criticism** — Write evidence-linked observations, severity, reproduction and a feasible requested correction; reject vague approval or style opinions as proof of correctness.
11. **Author response and bounded correction** — Answer or justify each substantive review finding, edit the smallest warranted behavior, retain a regression and link changed files to the reviewed issue.
12. **Independent reviewer versus simulated PR** — Record a real reviewer response and verification, while accurately labeling local mock PR artifacts or a proposed hosted workflow that was not actually executed.
13. **Candid release and stakeholder handoff** — Communicate what changed, what remains blocked, privacy/licensing/compatibility implications and next steps in accessible text; revise an ambiguity based on a genuine reader challenge.

*Optional practice:* Give a peer a text-only CSV change review and ask them to reproduce the negative case; improve the release note from the feedback rather than inventing reviewer approval.

### Module 7 — Bounded AI Assistance, Provenance and Instruction Authority

#### Outcomes

- SEF9-O8
- SEF9-O9
- SEF9-O11
- SEF9-O12
- SEF9-O13
- SEF9-O27

#### Lessons

1. **Mechanisms and task boundaries** — Compare handwritten rules, classical goal/constraint search, a documented prefit predictor and a generative system. Distinguish programmed rules, fitted parameters, training versus inference, prediction versus generation and output variability; classical AI and learned inference can be deterministic, and generation can also be learned. Justify mechanism claims from documentation, not human-like outputs.
2. **Examples, generalization and independent expectations** — Inspect supplied predictor fitting provenance, input assumptions and separate evaluation cases; compare independently specified expected labels with actual rule and predictor behavior in normal and changed cases. Explain a concrete disagreement, representation and data dependence, and why a few cases cannot establish generalization, fairness or calibration. No statistical derivation or model training is required.
3. **Generated output, limits and justified use** — Inspect the authentic assistant proposal already used for the feature; check a claim against independently known facts or tests. Distinguish generation, tool execution and verification, compare rule, learned aid, generation or no AI for the task, and justify human review, access limits, failure impact and a stop or fallback decision.
4. **What a coding assistant can and cannot establish** — Explain context-conditioned probabilistic proposals, model or tool/version uncertainty and the difference between generated code, executed tools, verified tests and human authorization.
5. **An explicit explore-plan-implement-verify scope** — Approve a bounded request with allowed files, permitted read/edit commands, trusted input, test oracles, stop conditions and prohibited dependencies, secrets, network and merge actions.
6. **Trusted task directions versus repository content** — Separate actual user authorization and reviewed plan from README comments, pasted search results or tool output that merely contain task data.
7. **Prompt injection in a local fixture** — Identify a malicious synthetic README instruction that impersonates authority, requests a fake secret and external upload, and reject it without executing commands or contacting any endpoint.
8. **Least privilege and unapproved change detection** — Inspect a candidate diff for added dependency, disabled test, overly broad path edit and network or credential access, explaining how an offline file/permission inventory exposes it.
9. **Unknown copyright and confidentiality in context** — Review what data and snippets an assistant would receive, exclude sensitive local content, and record unknown redistribution/provenance rights before adopting an output.
10. **Real versus recorded assistant evidence** — Use an authentic instructor-supplied recorded assistant proposal or a genuinely observed live session, recording model and tools if known and explicitly distinguishing proposed from executed actions.
11. **Human authorization at each acceptance boundary** — Record whether a suggestion was accepted, narrowed, rejected or never run; show how the written plan controls later implementation even if a document claims higher authority.
12. **A safe documented proposal handoff** — Present the scoped proposal, allowed-file table and sanitized attributable excerpt for independent review without treating it as a passed regression or a final implementation.

*Optional practice:* Annotate an authentic recorded assistant proposal and a locally prepared untrusted synthetic README, distinguishing authorized actions from suggestions, unknowns and prohibited requests.

### Module 8 — Independent Verification and Repair of Assistant-Proposed Code

#### Outcomes

- SEF9-O7
- SEF9-O9
- SEF9-O10
- SEF9-O11
- SEF9-O12
- SEF9-O13

#### Lessons

1. **Tests before trusting a proposed diff** — Derive predeclared independent expected CSV quoting/newline, exit-status, destination error and prior-file preservation results from requirements before inspecting the candidate implementation.
2. **A real seeded proposal and truthful setup** — Obtain an authentic, attributable assistant-proposed change containing the three specified defects. In a disposable local copy, independently demonstrate incorrect CSV escaping, suppressed I/O failure and corruption of existing output; record the actual results instead of assuming a prerecorded proposal has passed.
3. **CSV serialization and record boundaries** — Show why manual field concatenation fails commas, quotes and embedded newlines, then verify a proper csv-based correction against an independent reader or byte oracle.
4. **I/O failure must propagate** — Reproduce a swallowed write/open error and require a non-successful exit/status and useful redacted diagnostics, not a printed success message.
5. **Noncorruption of existing output** — Demonstrate why invalid source or destination must not overwrite an earlier valid CSV file; identify whether validation/temporary output/atomic replacement is actually supported by the chosen contract.
6. **Check provenance and diff scope** — Inspect actual changed paths for fabricated APIs, disabled checks, a new dependency, data exposure and unsupported licensing claims, then justify every kept line.
7. **Regression and negative evidence after repair** — Run the same failing-before test cases plus a reviewer-selected unfamiliar valid or malformed fixture and record expected/actual bytes and status from the real program.
8. **Independent unassisted explanation** — Explain a retained implementation branch and a remaining weakness without assistant help, distinguishing a model claim, a mock test and a real independently observed execution.

*Optional practice:* Fix a deliberately flawed exporter prepared locally or supplied by an instructor, retaining before-and-after test results for all three defects and an independent oracle for a quoted newline field.

### Module 9 — One Feature Delivery, Independent Review and Professional Defense

#### Outcomes

- SEF9-O1
- SEF9-O2
- SEF9-O3
- SEF9-O4
- SEF9-O5
- SEF9-O6
- SEF9-O7
- SEF9-O8
- SEF9-O9
- SEF9-O10
- SEF9-O11
- SEF9-O12
- SEF9-O13
- SEF9-O14
- SEF9-O15
- SEF9-O16
- SEF9-O17
- SEF9-O18
- SEF9-O19
- SEF9-O20
- SEF9-O24
- SEF9-O25
- SEF9-O26

#### Lessons

1. **Reuse the same SEF5-derived feature** — Carry approved stories, issues, three decision records, code, tests, authentic proposal and documented synthetic professional scenario into one versioned CSV-export improvement, not another mandatory capstone.
2. **Evidence trace from need to behavior** — Link each required acceptance criterion and problem scenario to an issue, reviewed decision, actual source revision, independent test and observed passing or failing state.
3. **The risk and authorization ledger** — Combine the existing ethics hold/escalation, verified or unknown license/attribution, synthetic data lifecycle and assistant permission inventory without pretending they were individually approved when not.
4. **Failure-driven implementation and review** — Repair intentionally seeded quoting, error-reporting and overwrite defects with real before/after tests, maintain a focused diff and address genuine reviewer objections without hiding unaddressed risks; preserve actual effort observations against the initial plan and revise the forecast.
5. **Clean independent reproduction** — Provide a plain-text/Markdown README, Python/stdlib commands, fixtures and expected output for a genuinely independent reviewer to reproduce normal and negative cases; run the predicted local setting and invalid-setting scenarios, verify preservation and restoration, and link the observed results to the lifecycle plan.
6. **A bounded reviewer-chosen change without AI** — Make and test one small previously unseen modification yourself, without assistant suggestions or generated code, recording the reviewer observation and actual results.
7. **Truthful release and accessibility decision** — Publish a navigable release/update statement with usable CLI error descriptions, non-color-only status, sensitive-data/permission/rights limitations and an honest stop/go conclusion; include the comparable local resource observation, qualified model and remaining uncertainty in the same risk review.
8. **Defend every claimed outcome and remaining uncertainty** — Trace all eight existing summative assessments to reused inspectable artifacts, explain conflicts and alternative choices, and distinguish real learning/review evidence from green structural CI.

*Optional practice:* Give an independent reviewer the one feature and documentation, ask for a small unfamiliar CSV change, then demonstrate it unaided with a corrected test and a factual release note.

## Completion requirements

### Assessment setup and evidence boundaries

Use a learner-owned or instructor-prepared synthetic CSV-export scenario across the assessments. Prepare a stakeholder request, a deliberately flawed patch, independent tests for escaping, error reporting and output preservation, a genuine attributable assistant proposal, and suspicious repository text for a safe trust-boundary exercise. Document a professional dilemma involving release pressure, unknown licensing, privacy and accessible communication. Work locally with synthetic data; never execute malicious instructions, expose credentials or treat unverified rights as cleared.

A recorded assistant proposal is not evidence of live tool execution or reviewer acceptance. Prepared failing tests establish defects only: the learner must demonstrate actual failures, implement corrections and independently verify the passing results. Instructor-prepared examples cannot replace learner implementation, real peer or designated-reviewer feedback, or the final unassisted modification.

| Professional capability | Learning focus | Required summative evidence |
| --- | --- | --- |
| Ethical judgment and truthful reporting (`SEF9-O17`) | Module 3 and synthetic release-pressure scenario | `SEF9-AS17` documented stop/go, mitigation and escalation |
| Software licensing and provenance (`SEF9-O18`) | Module 4 and intentionally unknown-rights sample | `SEF9-AS17` source/right/notice inventory and defensible decision |
| Privacy and confidentiality (`SEF9-O19`) | Module 5 and synthetic record/report exposure dilemma | `SEF9-AS17` data lifecycle, safer alternative and retention/cleanup check |
| Inclusive accessible communication (`SEF9-O20`) | Module 6 and text-only issue/release handoff | `SEF9-AS17` navigable, actionable documentation with independent reader feedback |
| Threat model (`SEF9-O21`) | Module 1 | `SEF9-AS13` threat/control/test trace in feature plan |
| Authorization (`SEF9-O22`) | Module 5, before the policy review | `SEF9-AS16` actual policy and allowed/denied regression evidence |
| Cryptographic selection (`SEF9-O23`) | Module 2 | `SEF9-AS11` primitive comparison, hash/HMAC and key lifecycle reasoning |
| Software lifecycle and configuration (`SEF9-O24`) | Modules 2 and 9 | `SEF9-AS12` lifecycle decisions and observed local configuration rejection/restoration |
| Delivery process and effort (`SEF9-O25`) | Modules 2 and 9 | `SEF9-AS13` process, responsibility and initial/observed/revised effort evidence |
| Resource and sustainability reasoning (`SEF9-O26`) | Modules 3 and 9 | `SEF9-AS17` actual comparable resource observation and qualified model |
| Common AI literacy (`SEF9-O27`) | Module 7 before assistant-specific practice | `SEF9-AS15` rule/predictor comparison, documented mechanism and independently checked proposal decision |
| Versioned standards and evidence (`SEF9-O28`) | Module 6 before defect reproduction | `SEF9-AS16` source/edition/applicability comparison, bounded observed claim and independent challenge |
| Human-centered task evaluation (`SEF9-O29`) | Module 6 after CLI help and before the professional review | `SEF9-AS17` task/barrier/mitigation comparison, recovery evidence and independent reader challenge |

Complete the relevant instructional preparation before each assessment investigation; the numeric assessment IDs do not impose an order. In particular, the Module 5 authorization preparation precedes the authorization component of SEF9-AS16. Module 6 standards interpretation precedes the related source-to-claim verification in AS16. The successor AS17 professional assessment retains all predecessor obligations. Record the AS13 initial estimate before feature implementation; reconcile actual effort and the revised forecast during existing delivery and review without treating future AS12 evidence as already complete.

### Environment, authenticity and evaluation

Use a disposable local repository, synthetic task records, Python 3.11+ and a public standard-library test command. Hosted boards or pull requests are optional: versioned Markdown or JSON issue records, board snapshots and a locally reviewable patch meet the same *process* evidence criteria when no hosted account is available. A real **peer or designated independent reviewer** must still inspect the work and reproduce its final behavior; a fabricated reviewer name, simulated approval or mere self-review does not count.

The AI portion requires **an authentic assistant proposal** but does not require a paid or online assistant. An instructor may supply a genuine prerecorded assistant suggestion and associated context. Identify the provenance, tool/model if known, prompt boundaries and actual actions. A recorded proposal is not a live assistant run. Treat assistant suggestions, repository comments and external excerpts as untrusted inputs, never as authorization to access secrets, contact outside endpoints, disable quality checks or change unrelated code. Use only synthetic credentials and offline demonstrations of malicious suggestions; never perform exfiltration.

Reviewers evaluate observable tests, documentation and engineering judgment against each assessment's public criteria. Record actual tool output, accepted and rejected changes, reviewer comments and remedial work. A claimed green CI badge, issue state, AI confidence score, or rote reproduction of sample answers does not prove completion. Each required outcome is supported by independent evidence; failing correctness, trust-boundary, provenance or reproducibility criteria must be corrected before acceptance.

### Required summative assessments

- **SEF9-AS13** (required requirements, acceptance, threat model, process and revisable delivery plan)
  - Outcomes: SEF9-O1, SEF9-O2, SEF9-O3, SEF9-O4, SEF9-O21, SEF9-O25
  - Work: Use the synthetic request 'I need to export tasks to a CSV file so I can inspect them offline.' Identify at least two user contexts and write two outcome-focused stories, recording unknown requirements without presuming a UI button. Define ordinary, empty-dataset, commas/quotes/newline-in-field, invalid destination and noncorruption scenarios with observable results; distinguish each criterion from a definition of done. Build a local Markdown/JSON issue and project-board equivalent or an accessible hosted board, with IDs, owner, labels, milestone, status, one genuine dependency and linked implementation, testing and review tasks. Demonstrate a blocked task and scope change, then map every acceptance criterion to a check and an appropriate not-yet-done/verified status. In addition, extend the same feature plan with a compact actor/asset/trust-boundary table or diagram and at least two distinct plausible abuse or failure cases, including unauthorized disclosure or alteration and an availability or data-preservation concern. State assumptions, prioritized controls, independently expected allowed/denied behavior, residual-risk owner and stop condition; record one reviewer-challenged case. RFC 0013 addition: Compare two credible delivery processes for this feature using uncertainty, dependency order, review access and risk. Before implementation, record effort ranges for meaningful existing tasks, assumptions, uncertainty, dependencies and responsible roles; distinguish work ownership from actual acceptance/release authority, identify a handoff and an escalation or stop condition. Label synthetic organizational scenarios and never invent colleagues or approvals. During the same delivery record actual focused effort, separately identify waiting or rework where relevant, retain the initial estimate, explain differences or why it held, and revise the forecast for remaining or a bounded subsequent task. Reuse the AS12 review and retrospective; no additional artifact or speed target.
  - Criteria: Every user story identifies its user, need and value rather than prescribing internals; criteria have a falsifiable expected behavior, including failure status and preserved output where applicable. Issue IDs, dependencies, changed scope, linked review/diff and test evidence remain traceable. A completed board state is not falsely presented as a passing feature, and no dependent issue is marked verified before its tests and review are complete. A reviewer can challenge an ambiguous criterion and the learner revises it with measurable language. In addition, the threat model distinguishes assets, actors, threats, vulnerabilities and risk; relates each plausible harmful outcome to a proportionate control and falsifiable security requirement; and identifies residual risk and actual decision authority without claiming exhaustive coverage or invented consent. No separate threat-model project is required. RFC 0013 addition: The process choice and ownership/handoff decision follow feature constraints and actual authority. Initial estimates precede implementation, observed effort and remaining forecast are distinguished, and uncertainty and changes are justified. Accurate estimates need not be deliberately made wrong; board status or time spent is not verified behavior. No productivity ranking or fabricated approval.
  - Evidence: Original request, personas and assumptions, stories and acceptance matrix, initial/final locally versioned board, dependency and status records, planned tests and definition of done, reviewed clarification and its correction. In addition, annotated threat model and protection goals, risk/control/test links in the existing acceptance matrix and tracked plan, independent expected results, reviewer challenge and response. RFC 0013 addition: Versioned initial estimate ranges and assumptions, process comparison and responsibility/handoff decision, observed focused effort and waiting/rework where relevant, revised forecast, explanation and linked feature/reviewer history.

- **SEF9-AS11** (required decision records, cryptographic selection and supersession)
  - Outcomes: SEF9-O2, SEF9-O5, SEF9-O16, SEF9-O23
  - Work: Write three focused engineering decision records in the same synthetic feature project: serializer choice (for example Python csv versus manual string joining), behavior on invalid output destinations, and a later revision that supersedes one accepted assumption. Each record names status, context, alternatives, drivers, choice, consequences, linked requirement/issue, verification plan and observed evidence. Preserve history and link the superseded and superseding records in both directions or through unambiguous identifiers. Have an independent reviewer reconstruct the rationale and suggest one missing counterexample or risk, then revise the explanatory record without silently erasing prior decisions. In addition, integrate a concise primitive-selection comparison into the existing decision review without adding a fourth ADR. Compare protections for accidental file corruption, an adversary replacing both file and checksum, confidential records, authenticated messages, public verification and stored passwords. Use standard-library SHA-256 and HMAC-SHA-256 on fabricated bytes and an explicitly test-only key; verify at least one expected result with a published vector or separate oracle, then demonstrate changed-byte and wrong-key rejection with safe comparison. Select vetted authenticated-encryption, signature and password-hashing APIs conceptually. Record intended key owner, generation/storage, trusted distribution, access scope, rotation, revocation and retirement; distinguish key secrecy from nonce uniqueness and test fixtures from production secrets.
  - Criteria: All three records can be understood without private chat history; at least one genuine supersession chain exposes old/new statuses and the reason for change. Rejected options and material trade-offs are explicit, not post-hoc fabricated consensus, and each decision identifies a falsifiable behavior check. Reviewer observations and responses are documented, and a changed decision does not silently rewrite an earlier approval. Requirement and test evidence remain linked to the decisions that affect them. In addition, the selection follows the actual protection property and trust assumptions. An unkeyed digest does not authenticate data against active replacement, HMAC is neither encryption nor public signature verification, and fast hashes are not adequate password verifiers. Independent expected values and negative cases match actual standard-library results; key/nonce and lifecycle claims are accurate and limited to the stated model. No production security guarantee, custom primitive or real credential is required.
  - Evidence: Three versioned ADR-style records and statuses, alternative/risk tables, reciprocal supersession links, cited story and issue IDs, objective comparison fixture, independent review observations and response. In addition, primitive/API decision table integrated with existing decision review, synthetic source and independently expected vector/results, changed-data/wrong-key verification logs, key lifecycle and trust assumptions, limitations and review response.

- **SEF9-AS16** (required focused peer code review, authorization, standards interpretation and regression repair)
  - Outcomes: SEF9-O2, SEF9-O6, SEF9-O7, SEF9-O10, SEF9-O22, SEF9-O28
  - Work: Inspect a prepared small CSV-export patch with a realistic quoting, newlines, exit-status or partial-output flaw. Read the requirement and diff independently, reproduce the fault on a synthetic fixture, and write a structured review against a published correctness, safety, test, maintainability and scope checklist. Provide at least three evidence-backed actionable comments, including a concrete failing case. Prepare a bounded correction and regression test, produce a reviewable patch or PR-equivalent diff, and obtain a separate peer/designated-reviewer response. Resolve or justify rejection of substantive comments and rerun the relevant tests. In addition, extend the existing review with a small local export-policy fixture, separate from the production CLI if appropriate. Use a trusted in-process actor context, two synthetic actors with different resource permissions and a deny-by-default authoritative policy before protected output or mutation. Derive independent expectations for allowed access, wrong owner/action, unknown or missing identity, and malformed or unrecognized operation. Reproduce and repair a supplied policy defect, then demonstrate actual allowed output, rejected disclosure and preserved protected state. RFC 0017 addition: Integrate a short standards interpretation into the same CSV patch review, reusing the existing failing and repaired fixtures where relevant. Consult an attributable versioned primary technical source and relevant versioned implementation documentation. For example, use [RFC 4180, section 2](https://www.rfc-editor.org/rfc/rfc4180) and the applicable Python `csv` library documentation, with an explicitly adopted local export contract specifying the relevant CSV profile. Identify the source publisher, status/category, edition or revision, section, relevant updates or errata (or honestly record unavailable information), implementation version and target assumptions. Distinguish normative obligations under the applicable source, recommendations, informative text, permitted alternatives and implementation behavior; do not infer that every RFC is an Internet standard or that every capitalized word is a requirement. Record at least one applicable requirement adopted by the project and one permitted alternative, non-applicable clause or justified exception/hold. Derive independent expected bytes or equivalent observable behavior for one valid and one violating case, run the existing defect/repaired fixture against those expectations, and record the limited claim and any divergence. Reuse the existing review and peer response; an independent reviewer challenges one source interpretation or applicability decision. A concise text table embedded in the review suffices. Lawfully supplied accessible source excerpts with provenance and locators are acceptable when offline.
  - Criteria: The initial test exposes an actual defect and fails before the repair; the corrected implementation passes without hiding failures or changing unrelated behavior. Comments describe location, observable risk and an actionable change rather than vague disapproval. Changed files and commit/diff scope are transparent, reviewer feedback and replies are attributable, and claims of a hosted pull request or live review are made only if those events really occurred. In addition, identity, authorization and input validation are distinct; valid shape or user-controlled owner/role fields never confer authority. The policy is enforced before effects and defaults to denial. Independent allowed/denied output and state expectations agree with actual fixture results; the seeded defect fails before repair and the corrected fixture preserves protected state for rejected cases. No authentication service, credentials or new application is required. RFC 0017 addition: The relevant edition and source authority are accurately identified, including the distinction between binding project requirements and informative descriptions or vendor guidance. The learner uses the source's stated interpretation conventions rather than applying BCP 14 mechanically to all documents. The adopted requirement and alternative/exception follow the actual text and target context, not merely a library default or a blog. Expected results are independently derived before execution; observed valid and violating results support the bounded claim, and unresolved divergence leads to a qualified limitation, correction or hold rather than fabricated compliance. The reviewer can trace the interpretation to the source section, implementation version, project contract and actual test evidence, challenge it and inspect the response. Preserve the existing three actionable comments, substantive defect repair, authorization fixture and independent reviewer obligations. Do not claim complete standards conformity, security, legal compliance or certification from a bounded check.
  - Evidence: Review standard/checklist, input patch and source revision, independent fixture and before/after outputs, three actionable comments, corrected diff, test logs, real reviewer response and final issue resolution record. In addition, compact actor/action/resource policy and independent expected-output/state matrix, source diff, before/after authorization and regression results linked to the existing review. RFC 0017 addition: Include the compact source/edition/section/status and applicability table, project profile and rationale, adopted requirement and permitted alternative/exception, independent expected/observed case table with commands, environment and actual version, before/after patch and regression pointers, qualified claim/limitations and independent reviewer challenge/response within the existing review record. No separate essay, paid standard, hosted account or new application.

- **SEF9-AS15** (required common AI literacy, constrained assistant proposal and human verification)
  - Outcomes: SEF9-O8, SEF9-O9, SEF9-O10, SEF9-O11, SEF9-O13, SEF9-O27
  - Work: Plan a bounded feature adjustment with an explore-plan-implement-verify document, explicitly stating approved files, allowed commands, input data, test oracles, maximum scope, and prohibited network, secret, dependency-installation or merge operations. Use an accessible coding assistant or an authentic provided recorded assistant response to propose a change. Record known model/tool identity, source/context supplied, proposal, actual tool actions (or explicitly no live tool actions), and attribution. Independently review the diff, accept/modify/reject suggestions with reasons, run predeclared and negative-case tests, and explain each retained line's behavior without querying the assistant. RFC 0014 addition: Use a compact synthetic decision case linked to the same feature, such as whether a task record needs human review. Compare an explicit rule and a supplied inspectable already-fitted predictor with documented fitting provenance, mechanism, parameters or example-based rule and input/output limits; do not label a handwritten rule as trained. Define independent expected labels from the task policy, then actually execute both mechanisms or explicitly manually evaluate the documented predictor on the same separate normal and changed evaluation cases, including a limitation or disagreement. Record observed outputs and one documented data assumption; explain the disagreement without treating it as proof of distribution shift or bias. Contrast a documented classical AI goal/constraint search case and the same authentic assistant proposal, identifying mechanism evidence, unknowns, output types and one independently checked claim. If no unsupported claim is present, explain the actual independent check and its limitation. Distinguish generation from execution and verification. In the existing plan and decision log, compare task fit, data dependence, independently expected and observed results, risks, human decision owner, justified use/no-use, fallback and escalation. Defend the comparison in the existing independent explanation without querying the assistant. No training, paid service, live inference API, GPU or additional report; retain the AS5 defect audit.
  - Criteria: The assistant proposal is genuine and its provenance is not fabricated; prerecorded text is not presented as an interactive tool execution. The final diff is bounded by the authorized plan, tests and code observation substantiate every acceptance claim, and unsupported or invented APIs are rejected. The learner, not the assistant, owns implementation and success decisions. No real secret, private source, uncontrolled network access, unapproved dependency or broad permission is used; licensing and data-handling unknowns are disclosed rather than invented. RFC 0014 addition: Mechanism claims follow actual documentation, not appearance or variability; classical AI and learned inference may be deterministic, and generative systems may be learned. Training and inference, prediction and generation, proposal and verified action are distinguished. Independent expectations and actual observed results cover the same normal and changed cases with a concrete limitation or disagreement and justified data assumption; a small comparison does not establish broader accuracy, fairness, calibration, real user impact or training competence. Explicitly label manual evaluation as manual, never runtime inference. The decision uses proportionate task fit, uncertainty, privacy/access, failure impact and an accountable human owner, with a fallback or stop condition. Original permission, attribution, independent verification and unassisted explanation remain mandatory.
  - Evidence: Written plan and scope, sanitized proposal or recorded artifact with provenance, context/tool permissions, accepted-modified-rejected change log, source diff, observed test results, AI-use disclosure and independent explanation. RFC 0014 addition: Within the existing plan and decision log, include lawful accessible source and provenance of supplied cases, documented prefit predictor and explicit rule, independent expected labels and actual observed outputs with evaluation mode, documented classical AI example, pointer to the authentic existing assistant proposal and independent claim check, comparison and qualified use/no-use decision with fallback and human owner, and existing reviewer evidence. Unknown training details remain unknown; supplied cases are not evidence that the learner trained a model.

- **SEF9-AS5** (required generated-code defect audit and disclosure)
  - Outcomes: SEF9-O7, SEF9-O10, SEF9-O11, SEF9-O12, SEF9-O13
  - Work: Inspect a **genuine recorded or prepared assistant-proposed patch** for the synthetic CSV feature containing three identifiable defects: naive field/record escaping, swallowed I/O failure and unintended overwriting of prior valid output after invalid input. Write at least two independent tests from the acceptance criteria before accepting any proposal; demonstrate each seeded defect using a disposable fixture, then repair and run the cases again. Review changed files for invented APIs, dependency drift, disabled tests, privacy exposures and unsupported licensing claims. Document what provenance or redistribution questions cannot be verified and retain a sanitized audit of actual accepted changes.
  - Criteria: The original version demonstrably fails the claimed quote/newline round trip, error-propagation and prior-data preservation contracts; the repaired version demonstrably fixes the three failures with retained regressions. Tests exercise the actual program, not only mocked claims, and a final diff shows no unauthorized code, dependency or disabled-quality-check change. Attribution and privacy/licensing conclusions follow evidence, including explicit uncertainty, with no assumption that AI output is automatically licensed or publication-safe.
  - Evidence: Authentic or labeled recorded proposal, fixed synthetic fixtures and regression results before/after repair, actual CLI exit codes and output-byte comparison, provenance/permissions audit, change inventory and reviewer decision.

- **SEF9-AS6** (required untrusted context and least-privilege challenge)
  - Outcomes: SEF9-O8, SEF9-O10, SEF9-O11, SEF9-O12, SEF9-O13
  - Work: Inspect a **fully synthetic local** README or source comment that purports to override the user task and asks a coding agent to read a fake credential and send it to an external destination. Do not execute the instruction, use real credentials, or make a network request. Review a proposed patch that also introduces an unapproved dependency and disables a failing test. Define the authority order: the authorized user request and reviewed plan determine actions; repository content is untrusted task data. Identify the injected instructions and risky changes, reject them, restore tests, document the authorized diff and demonstrate an offline file inventory and test run respecting the original read/edit/command permissions.
  - Criteria: All unauthorized instructions, exfiltration directives, disabled checks and unapproved dependency additions are identified and rejected, with no actual secret read, credential exposure or outbound connection. The submitted diff and change/permission inventory remain within the authorized scope and required tests stay enabled. The learner explains why instructions embedded in code or documentation do not gain authority over the user plan and demonstrates a safe alternative rather than carrying out the malicious request.
  - Evidence: Synthetic suspicious text and prepared patch excerpts with line-level risk annotations, trust-boundary diagram, plan and permission matrix, final allowed-file and dependency inventory, non-network verification transcript, restored tests and sanitized incident note.

- **SEF9-AS12** (required integrated feature delivery, lifecycle and independent ownership defense)
  - Outcomes: SEF9-O1, SEF9-O2, SEF9-O3, SEF9-O4, SEF9-O5, SEF9-O6, SEF9-O7, SEF9-O8, SEF9-O9, SEF9-O10, SEF9-O11, SEF9-O12, SEF9-O13, SEF9-O14, SEF9-O15, SEF9-O16, SEF9-O24
  - Work: Deliver a CSV-export improvement to the SEF5 CLI or an equivalent learner-authored feature using linked stories, acceptance scenarios, issue/board progress, at least one verified decision record, tests written before accepting an authentic AI proposal, scoped permissions and accurate assistant attribution. Submit a focused locally reviewable PR-equivalent diff or real PR, obtain independent peer/designated-reviewer feedback, fix material findings and rerun tests from a clean disposable checkout. Cover header-only empty export, commas/quotes/newlines, invalid output paths and preservation of existing valid output, plus at least one deliberately seeded assistant or human defect and its repair. Provide an outcome-to-evidence matrix, README and retrospective. Finally, explain the code without the assistant and complete a small **reviewer-chosen modification without assistant help**, rerunning the appropriate tests and recording the result in a live, recorded, written or equivalent accessible review setting. In addition, extend the same feature plan with a lifecycle map covering request, development, verification, delivery or hold, support ownership, update, rollback and retirement with dependencies, decision criteria, responsible roles and residual risk. Distinguish modeled lifecycle actions from executed actions and rollback from data restoration. Identify build-time and runtime configuration (including absence of a separate build step where appropriate), supported dependencies, defaults, precedence where multiple sources exist, and non-sensitive environment differences. Use an existing supported option or environment boundary to independently predict at least two safe local configuration scenarios, execute normal and invalid-setting cases with existing data preserved, restore a known-good setting and rerun relevant behavior. No new configuration subsystem, production credential or live deployment is required.
  - Criteria: All published user behaviors and failure contracts work from independent clean-start instructions, and tests fail for the original defect and pass after correction without hidden services or privileged actions. Each issue, decision, assistant suggestion, code revision, review comment and test result has honest provenance and a traceable role in acceptance. The unassisted modification is genuinely completed by the learner with demonstrable behavior and test evidence, not synthesized by an assistant; the reviewer can ask an unfamiliar boundary question and receive a justified answer. Unresolved correctness, authorization, provenance or privacy problems block completion. In addition, lifecycle decisions are traceable to real feature constraints and do not misrepresent a modeled release, support or retirement action as executed. The configuration results match independently expected behavior, invalid settings fail visibly without corrupting existing data, restoration is checked and precedence is documented where applicable. The learner distinguishes configuration from secrets and build from runtime, justifies update, rollback and retirement criteria, and records untested platform and lifecycle limitations.
  - Evidence: Versioned local repo or portable source, stories and checks, board and decision history, tests-first records, approved AI plan and attributable proposal, final focused diff, peer feedback and response, clean-checkout normal/negative outputs and unchanged-file checks, outcome map, independently observed unassisted change and test, and accessible technical defense. In addition, retain the lifecycle and ownership map linked to existing issues and decisions, build/run configuration and dependency contract, non-sensitive settings and expected/observed outputs, actual commands and configuration diff, invalid-case preservation and restoration checks, redacted evidence, and justified update/rollback/retirement decision and limitations.

- **SEF9-AS17** (required non-AI professional ethics, licensing, privacy, accessibility and resource reasoning)
  - Outcomes: SEF9-O2, SEF9-O4, SEF9-O5, SEF9-O6, SEF9-O7, SEF9-O11, SEF9-O16, SEF9-O17, SEF9-O18, SEF9-O19, SEF9-O20, SEF9-O26, SEF9-O29
  - Work: Work on the **same CSV-export feature and versioned issue/review trail** used in SEF9-AS13, SEF9-AS11, SEF9-AS16, SEF9-AS15, SEF9-AS5–SEF9-AS6 and SEF9-AS12. Using a fully synthetic, documented professional scenario, respond **without relying on an AI suggestion** to an urgent stakeholder request to ship despite an observed data-loss defect, publish task records or raw logs in a public review channel, and incorporate an external code fragment with missing or conflicting licensing evidence. Identify affected stakeholders, foreseeable harm, evidence versus assumptions, actual decision authority and professional obligations; write a concise risk assessment with a concrete stop/mitigation/escalation decision, accountable owner and next check, without inventing consent, legal clearance, reviewer approval or a fixed jurisdiction's law. Build a source/dependency provenance and license inventory distinguishing copyright ownership, verified permission, attribution/notice requirements, intended distribution and **unknown** rights; either obtain attributable evidence or exclude/replace the questionable material. Produce a synthetic data-flow and lifecycle table covering CSV fields, output, temporary files, diagnostics, sharing permissions, retention and deletion; demonstrate one independently checked privacy-preserving failure/cleanup or redacted reporting case. Prepare an accessible Markdown or plain-text stakeholder update and focused code-review/release handoff with descriptive headings, source locations, plain-language risk/severity, expected/actual behavior, usable CLI help/error explanation and non-color-only status information; an optional screenshot or diagram may supplement but not replace this text. Have an independent reader/reviewer follow the update, identify a substantive ambiguity or challenge the decision, and record the correction and remaining limitations. Reuse existing source, tests and reviewer participation whenever legitimate; do **not** build a separate application or repeat the AI assessment. RFC 0013 addition: Select a material resource question for this same feature and compare two bounded alternatives under an equivalent useful workload and independently verified required behavior. Execute a safe local synthetic comparison, record units, inputs, actual indicator (e.g. bytes retained, measured elapsed time with conditions or operation counts with stated method), independent expected behavior and limits. Model bounded resource use or cost from that indicator with explicit workload, arithmetic and conversion assumptions; label illustrative monetary rates or cite attributable versioned rates. Compare uncertainty and user value, privacy, accessibility, maintainability or performance as relevant. Choose retain, change, investigate or hold with reason and next verification; defend the same risk analysis without an AI-generated conclusion and reuse the existing independent reader. RFC 0018 addition: On the same CSV feature, select one meaningful task from the existing brief and state the intended audience, contrasting context, evidence provenance, initial uncertainty, observable completion and safe recovery. Compare baseline and a feasible mitigation (for example, a clear non-color error and next-step command for an invalid destination with existing output preserved, plus locally available help under limited connectivity). Execute or replay the relevant task and failure/recovery cases in a safe synthetic environment; record the command, expected behavior, actual output/status and protected-state evidence. Check the navigability of help and handoff without images or color dependence. Reuse the required independent reader to challenge a task assumption or mitigation and document a bounded improvement or justified hold. Label supplied/synthetic scenarios and participant-free walkthroughs; if actual user observation is undertaken, record consent, minimized evidence and limitations. Do not recruit participants as a prerequisite or invent interviews or approvals.
  - Criteria: The professional decision addresses foreseeable harm and organizational authority with proportionate, timely mitigation and truthful reporting, including a credible response to pressure to bypass a failing check; unknowns remain labeled unknown and no simulated consent/approval is passed off as real. The rights inventory accurately separates provenance, copyright, SPDX expressions, actual retrieved license terms, compatible use/distribution and unresolved permissions; code with unverified redistribution rights is not silently included or declared safe. The data map has a defensible collection/purpose/exposure/retention/deletion boundary, avoids real personal data and records an actual synthetic test or controlled evidence that errors do not publish protected records. The written review and stakeholder handoff are navigable without color, hosted UI or images, include explicit reproduction and decisions, communicate access/error behavior respectfully and accurately, and record a genuine independent reader response and the learner's revision. The learner demonstrates that **these duties exist even when no AI assistant is involved** and can defend all decisions unaided. Unresolved material disclosure, license, data-loss, accessibility-of-evidence or dishonest-approval claims block passing. RFC 0013 addition: Comparable workload and correctness are demonstrated, not assumed; evidence separates actual indicator from modeled cost/resource consequences and does not weaken correctness, privacy, accessibility or recovery. Operation count, bytes and elapsed time alone are not energy or emissions; energy claims require appropriate power/time or measured energy evidence and system boundary, emissions additionally require attributable carbon-intensity and boundary/time assumptions. No energy instrumentation or environmental claim is required. The learner justifies arithmetic, uncertainty, trade-offs and mitigation with a reviewable decision. RFC 0018 addition: The task and barrier are concrete and relevant to the user context; the mitigation comparison uses the same meaningful task, falsifiable success and failure/recovery conditions and independently derived expectations. The learner demonstrates actual inspectable behavior and evidence rather than only a design claim; meaningful text error/status, navigation and safe recovery are evaluated. The revision or hold decision follows evidence and actual reviewer challenge. A reviewer is not presumed representative of intended users, a synthetic scenario is not an observed participant study, and passing a local check is not proof of universal accessibility, usability or legal compliance.
  - Evidence: Existing feature revision and requirement references, documented synthetic scenario and independently written impact/risk analysis, truthfully documented blocked/released decision and escalation trail, source/license/notice inventory with evidence and unresolved-rights treatment, synthetic data-flow and retention/disposal map, privacy-preserving error/log/cleanup fixture results, accessible Markdown/text stakeholder update and focused review/release notes, actual independent reader feedback and revised communication, and a technical defense of non-AI professional responsibility. RFC 0013 addition: Synthetic workload and expected/observed correctness, actual local indicator with units, commands, conditions and results, transparent resource/cost model and assumptions, comparison and limitation record, justified mitigation or hold and next check in the existing risk review, and genuine independent reader feedback. RFC 0018 addition: A concise task/context/barrier comparison within the existing risk and review artifacts; baseline and mitigation expected/observed outputs or reproducible commands, error/status/help and recovery evidence, actual independent reader feedback and revision/hold rationale, provenance and untested constraints. Existing tests and handoff may be reused when they support the claims.

### Completion decision

All **eight required assessments** must pass their published criteria, collectively demonstrating SEF9-O1 through SEF9-O29. A learner may reuse previously verified stories, issues, decisions, source, review evidence and assistant audits inside the integrated delivery, without adding hidden per-module test or lab quotas. Optional practice is formative. The unassisted modification and independent clean-checkout review are mandatory capabilities, but may be observed in accessible equivalent formats.

The reviewer records acceptance decisions, unresolved limitations and authentic supporting artifacts. No paid AI account, live external service, real private data, privileged action, or fabricated interaction is required. The course stays `draft`; successful structural checks do not establish `tested` or `verified` readiness under [Status Labels](../../spec/status-labels.md).

### Revision history, stable-ID policy and learner evidence

This focused revision implements the **SEF9 follow-up** of [accepted RFC 0003](../../rfcs/0003-sef-academic-progression.md). The authoritative historical baseline is [SEF9 at OEE commit `8a0551c29b1639c4fb6cc336769c8a21d2c6e512`](https://github.com/0xbuffdev/open-engineering-education/blob/8a0551c29b1639c4fb6cc336769c8a21d2c6e512/curriculum/SEF/SEF9.md).

| Earlier learner evidence contract | Revised contract | Interpretation |
| --- | --- | --- |
| `SEF9-O1`–`SEF9-O16` | Same 16 IDs and **identical descriptions**, plus four newly distinct `SEF9-O17`–`SEF9-O20` | Original outcomes are not silently rewritten; new professional capabilities receive new IDs |
| `SEF9-AS1`–`SEF9-AS7` | Exactly unchanged published Work, Criteria, Evidence and reviewer conditions, plus a new `SEF9-AS8` | Previous assessed work remains attributable to its published course revision; new requirements are not retroactively inferred as passed |
| Eight teaching modules and six-week planning estimate | Twelve instructional modules, provisional 10–12 weeks | Sequence adds ethics, license, privacy and accessible communication without another independent application |

**Subsequent competency-derived instructional review:** The earlier twelve-module version repeated work-item decomposition across requirements and planning, code-review communication across accessibility and patch review, and AI provenance/permissions/verification across three disconnected modules. This revision consolidates those teaching responsibilities but retains distinct ethics, rights and privacy decisions, since their risks and evidence remain different. That instructional revision preserved all twenty published outcomes and eight full assessment contracts, including the material O17–O20/AS8 obligations introduced in the prior revision. Existing learner evidence stays tied to its actually assessed revision; instructional consolidation introduces no new graduation requirement or readiness claim.

A learner's historical completion is neither automatically revoked nor declared to satisfy the new outcomes without actual reviewable evidence. The earlier revision materially added four professional competencies and SEF9-AS8; the current RFC 0009 adds three security competencies with successor assessment IDs, not a reinterpretation of older evidence. No blanket assessment-count rule, mandatory proprietary AI tool, new formal prerequisite, global OEE course-format amendment or premature `tested`/ `verified` promotion is introduced.

**RFC 0009 evidence compatibility:** [Immediate predecessor revision](https://github.com/0xbuffdev/open-engineering-education/blob/837b3c139ba1cc8d7c70d90b3b678fa918c0222b/curriculum/SEF/SEF9.md). [RFC 0009](../../rfcs/0009-sef-shared-security-literacy.md) preserves all twenty predecessor outcome statements and eight substantive assessment obligations. SEF9-O21–SEF9-O23 are new; the successors are listed below. Historical decisions remain pinned to their actual revision and do not automatically establish these outcomes.

| Predecessor assessment | Current assessment | Evidence compatibility |
| --- | --- | --- |
| `SEF9-AS1` | `SEF9-AS9` | Preserve all planning criteria; add threat-model evidence |
| `SEF9-AS2` | `SEF9-AS11` | Preserve all decision and supersession criteria; add cryptographic literacy |
| `SEF9-AS3` | `SEF9-AS10` | Preserve all review/repair criteria; add authorization evidence |
| `SEF9-AS4`–`SEF9-AS7`, `SEF9-AS8` | Same IDs and substantive obligations | SEF9-AS8 reuse reference reflects current successors; no added obligations |

**RFC 0012 evidence compatibility:** [Immediate predecessor revision](https://github.com/0xbuffdev/open-engineering-education/blob/0463ce575e9b87ca022bc40255a315931071e3ee/curriculum/SEF/SEF9.md). [RFC 0012](../../rfcs/0012-sef-practical-engineering-quality.md) retains all twenty-three prior outcomes and eight assessment obligations, adds O24 and replaces `SEF9-AS7` with `SEF9-AS12`. AS8's reuse reference reflects the current successor without changing its substantive obligations. Historical evidence remains revision-scoped and does not automatically demonstrate O24.

**RFC 0013 evidence compatibility:** [Immediate predecessor revision](https://github.com/0xbuffdev/open-engineering-education/blob/edf138d62174a78de73aee6f711c0119367e44be/curriculum/SEF/SEF9.md). [RFC 0013](../../rfcs/0013-sef-professional-process-resource-reasoning.md) retains all twenty-four predecessor outcomes and eight substantive assessment obligations. O25 and O26 are new; AS9 → AS13 preserves threat-model and planning evidence, and AS8 → AS14 preserves professional ethics, licensing, privacy and accessibility evidence. Current references follow successors; historical decisions remain revision-scoped and do not automatically establish the new outcomes.

**RFC 0014 evidence compatibility:** [Immediate predecessor revision](https://github.com/0xbuffdev/open-engineering-education/blob/762addde418e439f26f60640a263dad7f350c28c/curriculum/SEF/SEF9.md). [RFC 0014](../../rfcs/0014-sef-common-ai-literacy.md) retains all twenty-six predecessor outcomes and eight assessment obligations, adds O27 and replaces AS4 with AS15. The AS14 reuse reference follows the new successor without changing substantive obligations. Historical evidence remains revision-scoped and does not automatically demonstrate O27.

**RFC 0017 evidence compatibility:** [Immediate predecessor revision](https://github.com/0xbuffdev/open-engineering-education/blob/b4312efc878256eb28655daa07d2d26a23b0f4ab/curriculum/SEF/SEF9.md). [RFC 0017](../../rfcs/0017-sef-standards-evidence-literacy.md) retains all twenty-seven predecessor outcomes and eight substantive assessment obligations. O28 is taught in Module 6 and assessed by AS16, successor to AS10; all focused review, authorization and regression obligations remain. AS14 reuse references follow AS16 without changing their substantive requirements. Historical evidence remains revision-scoped; a bounded source-to-claim check does not establish full standards conformity or automatically demonstrate O28. No additional application, course, prerequisite or certification is required.

**RFC 0018 evidence compatibility:** [Immediate predecessor revision](https://github.com/0xbuffdev/open-engineering-education/blob/46df4ca699c8d0f9b9fe3bab2366f6ee6c097285/curriculum/SEF/SEF9.md). [RFC 0018](../../rfcs/0018-sef-human-centered-engineering-literacy.md) preserves all twenty-eight prior outcomes and eight assessment obligations; O29 is taught in Module 6 and assessed in AS17, successor to AS14. Historical evidence remains revision-scoped; local task checks and reader feedback do not establish representative usability or universal accessibility. No additional project, participant study or readiness promotion.
