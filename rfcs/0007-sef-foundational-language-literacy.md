# RFC 0007 — Foundational programming language literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** [SEF maintenance #273](https://github.com/0xbuffdev/open-engineering-education/issues/273) (related scope review; not approval)
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Establish bounded, assessed literacy in lexical capture, alternative programming styles, generic type relationships and explicit state alternatives within the existing SEF2 course. Keep Python and its standard library as the only required environment. Preserve all previous outcomes, assessment obligations, prerequisites, course and module boundaries, and the six required assessments. Keep language-specific and implementation depth in the existing downstream courses or separately governed specialist scope.

## 2. Problem

At [public source revision 4c538bef1633](https://github.com/0xbuffdev/open-engineering-education/tree/4c538bef1633d12dda109acb58f772a77d38a2fd), SEF2 Module 4 teaches local name lookup, functions and execution; Module 6 and AS3 assess aliasing, mutation and non-mutation contracts. Neither requires reasoning about a function that retains an enclosing binding after its defining call returns. Module 10 and AS6 already compare functions/dictionaries with classes and assess object composition, so basic object orientation does not require a new outcome. Module 11 and AS6 require typed collections, optional results and runtime validation, but not a relationship between the type of an input and its result across different concrete types, or a result with distinct valid payloads for different tags.

These omissions matter when engineers must predict callbacks that retain configuration or state, reuse an operation without losing its type contract, and represent success and failure without contradictory flags. They do not demonstrate that learners fail these tasks or that every programming paradigm must be taught to equal depth. Adding mandatory evidence changes the completion contract and therefore requires an RFC.

The [CS2023 Foundations of Programming Languages core](https://csed.acm.org/fpl-cs-core/) covers language abstractions, programming paradigms, type systems and execution. The [Python 3.11 execution model](https://docs.python.org/3.11/reference/executionmodel.html) specifies enclosing scope and rebinding; [typing documentation](https://docs.python.org/3.11/library/typing.html) explains type variables and the limits of annotations at runtime. These are rationale and mechanism references, not a mandatory external syllabus or accreditation claim.

### Existing ownership and boundaries

| Existing source at reviewed revision | Required capability to retain | Boundary |
| --- | --- | --- |
| [SEF2](../curriculum/SEF/SEF2.md), O3/O4/O6/O11/O12, AS3/AS6 | State, function decomposition, aliasing, composition, annotations and validation | Add bounded transfer of these mechanisms, not a second project |
| [SEF4](../curriculum/SEF/SEF4.md), O3 | Recursive algorithms and call-stack reasoning | No duplicate recursion assessment |
| [SEF5](../curriculum/SEF/SEF5.md), O14/AS7 | Interface, valid/invalid input, error/side-effect contracts and replaceable dependency evidence | Apply previously learned state representation where useful; no new compulsory representation or assessment |
| [SEF11](../curriculum/SEF/SEF11.md), O11/AS7 | Formal recognition, derivations and parse trees | Preserve [RFC 0006](0006-sef-formal-computational-reasoning.md) |
| [SEF6](../curriculum/SEF/SEF6.md), O3/O8, AS2/AS5 | Separate translation units, compiler/linker stages and diagnosis | No duplicate linker task; explain the grammar-to-translation connection in existing preparation |
| [APP18](../curriculum/APP/APP18.md), O4 | JavaScript lexical capture, receiver behavior and actual defects | Retain language-specific depth |
| [APP19](../curriculum/APP/APP19.md), O4/O6/O7, AS2/AS3 | TypeScript narrowing, exhaustiveness, generics and runtime boundaries | Retain actual compiler evidence |
| [SYS2](../curriculum/SYS/SYS2.md) | Rust variants, traits, generics and closure ownership | Retain language-specific implementation and ownership depth |

## 3. Proposed change

### SEF2: function values and lexical capture

Introduce new outcome `SEF2-O13`:

> Trace and implement a small function-valued abstraction that uses lexical capture, distinguish independent captured bindings from shared mutable state, and compare an explicit imperative computation with a side-effect-free transformation under the same behavioral contract.

Use existing Module 4 after the local-scope lesson for a focused lesson on nested functions, free variables, returned functions and lookup in enclosing function scope. In existing Module 6, after function effects and shared defaults, distinguish rebinding with `nonlocal`, shared mutable objects, and per-call captured bindings; connect to the already taught ownership and independent state traces. Separate preparation by primary objective; do not prescribe extra module labs.

Extend existing AS3 as successor `SEF2-AS7` (same state-ownership investigation), preserving every prior outcome, Work, Criteria, Evidence and review case. Add O13 to its mapping and require the following compact addition:

- Work: Trace an unfamiliar small function that returns a callable using an enclosing binding. Implement a configurable predicate or equivalent transformation, create two independently configured callables, and compare their outputs with a direct loop or explicit parameter implementation. Diagnose one supplied shared-capture or late-binding defect and repair it. Explain a supplied simple declarative rule and its distinction from prescribing execution steps; no additional logic language or logic engine.
- Criteria: Predict invocation results after the defining call returns; distinguish captured binding lookup from a universal value snapshot, shared-object mutation from rebinding, and the two independent environments. The direct and function-valued implementations satisfy the same contract on normal, empty and boundary inputs with independently derived expectations. The repair actually distinguishes independent and shared state. Explain when the simpler explicit loop or parameter is preferable; do not infer that a callable or a comprehension is necessarily pure.
- Evidence: Small source fixture, predicted and observed traces for both callables and the faulty case, regression results, concise alternative-style comparison and correction record integrated with the original investigation.

### SEF2: generic relationships and explicit result alternatives

Introduce new outcome `SEF2-O14`:

> Express and explain a simple generic input/output type relationship, model mutually exclusive result alternatives with explicit tags and variant-specific payloads, and validate and consume unfamiliar valid and invalid cases without treating annotations as runtime enforcement.

In existing Module 11 after annotated collection interfaces, teach a Python 3.11-compatible `TypeVar` relationship before a concrete result example. Following optional results, teach explicit result alternatives, a discriminator and payload constraints, distinguishing a union of complete alternatives from a collection of independent optional fields. Retain the existing runtime-trust and integrated-defense sequence. Do not require a third-party static checker or a new project.

Extend AS6 as successor `SEF2-AS8`, preserving all original work, criteria and evidence including the existing task lookup returning `Task | None`, independent instances, actual validation and CLI/storage behavior. Add O14 to its mapping:

- Work: In the same investigation, annotate one small reusable operation whose input element type determines its returned value type (for example, a selection operation returning an element or absence). Use two concrete element types, predict its result type and behavior, and compare with an annotation that loses the relationship. Explain in a small supplied signature example how parametric reuse differs from subtype substitution or selecting an overload; no implementation of a type checker. Model a separate domain-boundary success/failure result with distinct tag and payload alternatives. Validate an untrusted supplied record, consume both alternatives, reject unknown tags and mismatched payloads, and challenge one previously unhandled case. The example may use the current application or a small local fixture; do not change the original persisted task format or lookup contract.
- Criteria: The annotated relationship remains consistent for both input types; an unrelated output type is not justified by the generic parameter. State the distinction between static checking, dynamic value behavior and runtime validation. The result alternatives admit their declared payloads and exclude contradictory combinations under explicit validation; the consumer distinguishes success, failure and malformed data. The learner must not claim that Python annotations or a union annotation alone enforce exhaustiveness or reject invalid runtime input. Expected results and negative tests are independent of the implementation; retain all original AS6 criteria.
- Evidence: Annotated function and two concrete uses, written type reasoning, state/variant representation and consumer, independent positive/negative expected results and observed tests, and the existing integrated defense.

### Sequencing and scope

Keep the existing eleven modules and the six required summative evaluations. The new lessons must have distinct primary objectives; their final boundaries are subject to review under the [Curriculum Design Guide](../curriculum/DESIGN-GUIDE.md). No change to SEF2 entry requirements, SEF4 recursion, SEF5 completion, or specialist program admission. Existing SEF5 interface evidence can use any suitable representation; do not mandate a second variant-model submission. SEF6 may clarify the relationship of parsed syntax to translation and runtime, preserving existing required diagnosis and C11 scope. Formal semantics, compiler construction, advanced polymorphism, variance proofs and additional paradigms at implementation depth remain outside this proposal.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages and decision |
| --- | --- | --- |
| Leave current contracts unchanged | No additional learner or migration burden | Does not require capture reasoning, relational generic contracts or explicit variant handling; not preferred |
| Add optional examples only | Useful preparation without new criteria | Does not establish required transferable competency |
| Require another programming language or theory course | Broader implementation and comparison | Duplicates existing downstream study and burdens beginner entry; reject |
| Integrate bounded evidence into current AS3 and AS6 | Reuses state reasoning, existing fixtures and assessments | Preferred, subject to proportionate effort, steward acceptance and independent review |

## 5. Impact assessment

### Existing courses and programs

Only SEF2 required outcomes and two existing assessments change; update its catalog graduate summary and affected preparation references if necessary. Preserve all previous outcome wording and substantive assessment obligations, all existing course/module/assessment counts, prerequisite graph and five program boundaries. The proposed SEF6 clarification is instructional only and requires a source comparison before implementation. No new course, mandatory language, service, standalone assessment or program-wide format change.

### Implementations

Toolkit, Workspace and other consumers must represent the exact revised course identity, outcome IDs and successor assessment IDs when explicitly adopting the new source. Existing release manifests and learner evidence remain unchanged. The type exercises use Python 3.11 or later, with standard-library typing and local tests; no additional runtime dependency, paid tool or hidden grader.

### Evidence and status labels

New capabilities require actual evidence against the new revision; an earlier AS3 or AS6 pass does not imply O13/O14 achievement. Course status remains draft. No automatic regrade or equivalence. The existing status-label and independent evidence rules remain unchanged.

### Conformance, licensing and governance

No change to specification-wide conformance, licensing, attribution, contribution or governance rules. Apply the existing RFC and personal DCO process before binding changes.

## 6. Compatibility and transition

The course contract changes materially. Preserve historical `SEF2-AS3` and `SEF2-AS6` evidence at its original revision. Document AS3 → AS7 and AS6 → AS8 and verify all retained Work, Criteria, Evidence and review cases. Update only affected preparation references and regression fixtures, not immutable historical releases. Do not infer identity from assessment position. A later adoption must reconcile revision-keyed exports, resources, navigation and evidence without silently repinning learners.

## 7. Risks and mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Beginner cognitive overload | High | Stage function capture after ordinary calls and mutable-state reasoning; place generic and variant work after existing object/annotation preparation; reuse tiny fixtures |
| Summative congestion | High | Split independent capabilities across the existing AS3 and AS6 activities, retain compact evidence, measure novice and reviewer effort before readiness |
| Confusing typing with enforcement | High | Include a wrong runtime type and mismatched tag/payload challenge; require actual validation |
| Duplicate specialist instruction | Medium | Keep APP18/19 and SYS2 language-specific requirements unchanged; no compiler project |
| Historical evidence mismatch | High | Use explicit successors and immutable source identities; check references and consumers before release |

## 8. Validation plan

Before implementing, inspect the exact predecessor outcome/assessment blocks and all affected references. Compare every existing substantive obligation with its successor, verify mappings and ordinal integrity, and confirm unchanged prerequisites, counts and status. Independently derive expected callable results for two configurations and a faulty shared-state case; exercise generic relationship examples with two concrete input types, empty or absent results where relevant, and valid/invalid tagged records. Demonstrate the runtime behavior rather than claiming a static checker was run. Validate actual examples without publishing reusable assessment answer keys. Run applicable SEF, all-catalog outcome, link, public-boundary, Markdown, DCO, Toolkit and consumer checks; record unrun checks.

Estimate provisional incremental workload before merging implementation, distinguishing learning/practice, submission and review time. The present 10–12-week range is not verified; hold any claim of adequacy until reviewed and measured. Obtain independent academic and technical review, actual learner effort and feedback through existing readiness routes. No learner evidence or execution is claimed by this proposal.

### Delivery and verification

Accept or revise the RFC publicly first. Implement the affected current course, catalog/reference clauses and regression checks in a separate reviewed PR. Document predecessor/successor mappings and reconcile consumers before release selection. The proposal authorizes neither implementation nor release.

## 9. Open questions

Whether the bounded addition fits current novice study and review effort, whether an existing artifact can support both new capabilities without a separate fixture, and whether a particular SEF6 translation clarification is necessary. The distinct collaboration and CLI-capstone question in #273 remains separate.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, recorded under delegated acceptance authority in [PR #296](https://github.com/0xbuffdev/open-engineering-education/pull/296#issuecomment-7313891255)
- **Rationale:** Require observable shared language literacy in the existing SEF2 investigations without duplicating APP/SYS specialization or adding another course, module, language or project.
- **Conditions:** Preserve predecessor obligations, prerequisites, draft status and historical evidence. Require review, technical checks and learner workload evidence; no release, readiness promotion or independent acceptance follows from this decision.
- **Implementation pull request:** [PR #297](https://github.com/0xbuffdev/open-engineering-education/pull/297), merged 2026-12-01 at [`f936d01915e7`](https://github.com/0xbuffdev/open-engineering-education/commit/f936d01915e798c6619bccca6539036265cb3577). Follow-up repository validation repairs and independent learner review remain separate.
