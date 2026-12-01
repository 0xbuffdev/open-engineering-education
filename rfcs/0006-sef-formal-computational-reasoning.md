# RFC 0006 — Foundational formal and computational reasoning in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [Curriculum maintenance #272](https://github.com/0xbuffdev/open-engineering-education/issues/272) (related review, not a finding-specific approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Extend the existing SEF11 discrete mathematics and SEF4 algorithms courses with bounded, independently assessable formal-language, computability and complexity literacy. Preserve the existing five-program architecture, SEF prerequisite order, course identities, and all current assessed competencies. No new course, module, standalone assessment, language implementation project or specialist theory prerequisite is needed.

## 2. Problem

At public source revision [b7d697b](https://github.com/0xbuffdev/open-engineering-education/tree/b7d697bf4b3f3f85e6cd6c5f3e41f29b2d069232), [SEF11-O8 and AS5](https://github.com/0xbuffdev/open-engineering-education/blob/b7d697bf4b3f3f85e6cd6c5f3e41f29b2d069232/curriculum/SEF/SEF11.md#L253-L257) establish graph and deterministic-state reasoning, reachability and invariants. They do not require a recognizer for a specified regular language, grammar derivation or parse-tree interpretation. An optional finite-state parser trace does not establish required mastery. [SEF4 Module 7 and AS6](https://github.com/0xbuffdev/open-engineering-education/blob/b7d697bf4b3f3f85e6cd6c5f3e41f29b2d069232/curriculum/SEF/SEF4.md#L304-L308) establish strategy comparison, dynamic programming, independent oracles and pseudo-polynomial cost reasoning; they do not require a distinction between decidability and efficiency, P and NP, or a correct reduction direction.

The [CS2023 Algorithmic Foundations core](https://csed.acm.org/al-cs-core/) identifies formal language/automata relations, complexity and computability as foundational topics. The [MIT 6.045J theory syllabus](https://ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/pages/syllabus/) illustrates the broader specialist depth, not a template to transplant into SEF. These are public scope references, not accreditation requirements or evidence that a particular OEE workload is feasible.

The required SEF exit should include elementary reasoning about what inputs a computational model accepts, whether a problem has an algorithmic solution, and whether an algorithm's cost is practical under a declared representation. Adding topics without requiring evidence would not establish those competencies. Existing outcome and assessment obligations must remain, and changed completion criteria require an explicit public decision.

## 3. Proposed change

### SEF11: formal languages and finite recognition

Use the existing Module 8, after finite-state models and invariants and before the integrated investigation. Teach the distinction between alphabet, string and language; acceptance by a deterministic finite automaton with total transitions and accepting states; the correspondence with simple mathematical regular expressions; grammar productions, derivation and parse tree; and the distinction between finite-state recognition and unrestricted nesting. Reuse finite graphs, sets and induction already taught. Split instructional units only where primary objectives differ; no new module is required.

Proposed new stable outcome `SEF11-O11`:

> Construct and trace a deterministic finite recognizer for a simple regular language, derive strings and interpret a parse tree from a small supplied context-free grammar, and explain the limits of finite-state recognition for unrestricted nesting.

Extend the existing AS5 assessment activity rather than creating another submission. Proposed successor assessment ID `SEF11-AS7` replaces AS5 for new revisions and preserves all existing AS5 Work, Criteria and Evidence requirements. Add O11 to its outcome coverage. Additional work within the same state/graph investigation: given an unfamiliar simple regular expression or equivalent language specification over a finite alphabet, construct a complete DFA, trace accepted/rejected inputs including the empty string and justify acceptance against the specification. For a small supplied context-free grammar, show a valid derivation and matching parse tree, and reject a supplied invalid derivation or tree; explain why unrestricted balanced nesting cannot be recognized with a fixed finite number of states (using a supplied argument about indistinguishable prefixes, not a new formal proof syllabus).

Additional criteria: transitions cover the declared alphabet for every state; start and accepting states, complete input consumption and final decisions are correct; the derivation uses only permitted productions and its leaves in order yield the derived string. A finite sample alone is not a proof of language equivalence. Distinguish mathematical regular expressions from programming-library extensions. Additional evidence: state/transition table, independently expected accept/reject traces, derivation/tree, corrected negative case and bounded explanation of nesting. Reuse the existing integrated AS6 defense to address O11; preserve all other AS6 obligations, with a successor identifier if its binding contract materially changes. Prefer keeping AS6 unchanged and map O11 only to the successor of AS5 if the existing defense can remain fully valid without requiring new AS6 work.

No general parser generator, arbitrary regular-expression conversion algorithm, proof of the pumping lemma, compiler implementation or new mandatory tool is required.

### SEF4: computability and tractability

Use the existing Module 7 after algorithm selection, recurrence and pseudo-polynomial complexity; connect to the already studied graph problems and finite recognizer model. Teach decision problems and total deciders; decidability versus running time, with a supplied halting-problem argument; input length versus numeric magnitude; P and NP as classes of decision problems, polynomially verifiable yes-certificates, NP-completeness and the open P versus NP question at conceptual depth; and direction of polynomial-time reductions.

Proposed new stable outcome `SEF4-O15`:

> Distinguish decidability from resource-bounded tractability, classify elementary decision-problem and certificate examples with justified input-size assumptions, and explain a supplied polynomial-time reduction in the correct direction and the limits of its conclusion.

Extend the existing AS6 strategy-comparison activity rather than adding an independent assessment. Proposed successor assessment ID `SEF4-AS8` replaces AS6 for new revisions and preserves all original AS6 Work, Criteria and Evidence. Add O15 to its outcome coverage. Additional work: use the existing coin problem's binary input-size discussion to distinguish pseudo-polynomial from polynomial bounds; reason about a supplied halting-problem contradiction, distinguish failure to terminate on a particular run from undecidability; compare a known polynomial-time decision problem with an unfamiliar certificate-verification example; trace a supplied simple reduction (for example, reachability in a nonempty finite directed graph to the nonnegative shortest-path decision problem using unit-weight edges and threshold `|V|-1`, including the source-equals-target case). Explain why the mapping takes polynomial time and preserves yes/no answers in both directions. No construction of a reduction from SAT or a general hardness proof is required.

Additional criteria: distinguish total decision procedures from partial procedures and from finite empirical observations; define P by deterministic polynomial-time decision, NP by polynomial-length certificates verifiable in polynomial time (with respect to encoded input), and state P is contained in NP without asserting P differs from NP. Do not equate NP with non-polynomial time or NP-hardness with undecidability. Correctly identify the source and target of the reduction and what an efficient target solver would imply for the source. The existing coin example does not establish NP-hardness merely from its dynamic-programming bound. Additional evidence: a short worked comparison and certificate trace, input-size reasoning, supplied argument explanation, reduction mapping with yes/no cases and corrected misconception. These extend the existing assessment, not the number of required submissions.

### Boundaries and sequencing

SEF11 precedes SEF4 under the existing prerequisite graph. Keep SEF11's arithmetic bridge, every current outcome, graph/proof criteria, SEF4's implementations and independent oracles, and the current SEF10 admission rules. Update SEF catalog graduate outcomes only as needed to accurately summarize the newly required capabilities. Do not change other programs, require an additional course, move specialist depth into the common exit, or set a fixed lesson count. Review explicit references to replaced assessment IDs (including SEF4 preparation and integration) and successor outcome coverage in the same implementation PR. Separate lesson boundaries for recognition, grammar, computability, complexity and reductions according to the [design guide](../curriculum/DESIGN-GUIDE.md), not a uniform count.

## 4. Alternatives considered

| Alternative | Advantage | Reason not preferred |
| --- | --- | --- |
| Keep the existing contract | No migration or additional study | Does not establish the missing common-exit competencies |
| Add only optional instructional examples | Low impact and useful preparation | Cannot support a claim of required competency |
| New mandatory theory or compiler course | More time for proofs and implementation | Disproportionate to the bounded foundational capability; duplicates existing mathematical and algorithmic preparation |
| Integrate focused work into existing SEF11 and SEF4 | Reuses prerequisites, examples and assessments | Preferred, subject to workload and meaningful criterion review |

## 5. Impact assessment

### Existing courses and programs

The two existing course files and relevant catalog/reference clauses change in a separate implementation PR after acceptance. Existing 76 course identities, program boundaries, direct prerequisites, required course counts and course format remain unchanged. Six SEF11 and seven SEF4 required assessments remain; successor identifiers are not additional assessments. All prior competencies remain mandatory. No change to other course requirements without separate evidence and approval.

### Implementations

Toolkit exports and assessment context must report the new source-bound IDs and criteria; Workspace and other consumers must update revision-keyed navigation, resources and derived content only when explicitly adopting the new release. No new export schema or runtime compatibility adapter is proposed. Confirm no accidental mapping by ordinal or title.

### Evidence and status labels

Prior course completion remains attributable to the original exact revision, including the earlier AS5/AS6 identifiers. The new competencies require actual evidence; no automatic equivalence or retroactive requirement. All courses remain draft. Required independent review and learner evidence are unchanged.

### Conformance, licensing and governance

No change to repository-wide conformance, status rules, licensing or contributor obligations. A course claiming completion against the revised contract must evaluate every new and retained outcome. Steward acceptance is not independent validation.

## 6. Compatibility and transition

The two course completion contracts change materially, although the `v0.2.0` format does not. Preserve all original outcomes and record explicit AS5 → AS7 (SEF11) and AS6 → AS8 (SEF4) predecessor/successor relationships, with all original criteria retained. Update dependent references and any intentionally revised integrated-assessment IDs, catalog summaries and validation fixtures coherently. Keep published releases and historical evidence immutable. Do not infer new-course completion from an earlier pass; an assessor can review old evidence and collect the missing evidence against the new revision. No automatic regrade or consumer repin.

## 7. Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Excessive theoretical breadth | High | Bound common literacy to small supplied cases; hold specialist proofs and implementation |
| Overloaded AS5 or AS6 | High | Integrate compact tasks, reuse evidence, estimate incremental study and review effort before implementation, validate with learner evidence; revise scope if infeasible |
| Topic exposure mistaken for mastery | High | Explicit outcome, work, criteria and negative cases |
| Broken assessment references | High | Explicit replacement map, inspect exact downstream IDs and release-keyed consumers |
| Mistaken computational claims | High | Independent expected outcomes, reduction-direction and input-size checks; qualify empirical observations |
| Unsupported access | Medium | Hand traces, diagrams with text equivalents and free local Python as optional verification; no paid resources or new runtime dependency |

## 8. Validation plan

Review the implementation against the accepted wording and original course clauses. Confirm all original outcome definitions and assessment work/criteria/evidence remain, new IDs are unique, and every new outcome is actually assessed. Check sequential instruction and prerequisites, module coherence, catalog summaries, previous and new source identities and absence of hidden submissions. Validate unfamiliar accepted/rejected recognizer inputs, invalid derivations, a supplied halting argument, certificate reasoning, binary input-size comparisons and yes/no-preserving reduction examples independently of learner output. Keep assessment examples distinct from exact reusable answer keys. Validate changed course files, all-catalog outcome checks, SEF integrity, regression tests, links, Markdown, public boundaries, DCO and applicable Toolkit/consumer export tests. Record exact source and test results, unrun checks and workload assumptions. Obtain actual independent review and learner effort/feedback before readiness promotion. The proposal alone establishes no execution, learner or review evidence.

### Delivery and verification

Accept this proposal through public governance first. Implement the two courses, affected catalog/reference clauses and tests in a separately reviewed coherent source change. Preserve historical source and assessment identity; reconcile the affected consumers before a new release. No release authorization accompanies this RFC.

## 9. Open questions

The incremental time needed for novice practice and assessment review is unmeasured. Validate a small worked and unfamiliar example for each distinct competency during implementation and record provisional effort; retain the current duration ranges only if a defensible workload estimate supports them. Review whether the proposed integrated assessment requires any binding change; do not add a redundant defense.

## 10. Decision

- **Decision:** Accepted for implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward (0xBUFF), delegated acceptance recorded in the [public decision](https://github.com/0xbuffdev/open-engineering-education/pull/294#issuecomment-7313043709)
- **Rationale:** Integrate the missing required capabilities into existing course contracts rather than provide optional-only exposure or create a new mandatory theory course. Preserve all prior competencies and the six/seven assessment counts.
- **Conditions:** Preserve historical evidence and prerequisites, free accessible study, bounded foundational scope, successor assessment identity, verification and provisional workload. Independent review and learner trials remain outstanding; both courses stay draft. No release authorization.
- **Implementation pull request:** [PR #295](https://github.com/0xbuffdev/open-engineering-education/pull/295), merged 2026-12-01 at [`4c538bef1633`](https://github.com/0xbuffdev/open-engineering-education/commit/4c538bef1633d12dda109acb58f772a77d38a2fd). Independent review, learner trials and release adoption remain separate.
