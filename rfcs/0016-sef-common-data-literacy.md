# RFC 0016 — Common data modeling and management literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Make common data modeling an observable programming foundation in SEF2. Extend its existing task-manager investigation with a bounded two-entity data fixture, concrete identifiers, relationships and enforceable cross-record constraints. Retain file-integrity and CLI obligations, mathematical preparation in SEF11, engineering verification in SEF5 and professional data stewardship in SEF9. Do not introduce a SQL prerequisite, second application, new course, module or separate summative assessment.

## 2. Problem

At [reviewed source 1093d1f359d1](https://github.com/0xbuffdev/open-engineering-education/tree/1093d1f359d1441067c62b1f383de6aa36c78db2):

| Owner | Existing evidence | Remaining boundary |
| --- | --- | --- |
| [SEF2](../curriculum/SEF/SEF2.md), Modules 8–10, O5–O7/O9–O11, AS4/AS5/AS8 | Unique nonempty task identifiers, schema validation, exact-byte preservation on failed replacement, persistent CRUD, class invariants and mutable-state ownership | No required distinction between entity identity and representation across two entity types, relationship cardinality, dangling references or invalid related-record deletion |
| [SEF11](../curriculum/SEF/SEF11.md), Module 4, AS2 and AS5 | Finite sets, function tables, relation properties, composition and state reasoning | Mathematical evidence complements domain modeling; SEF11 follows SEF2 and cannot be an undeclared earlier prerequisite |
| [SEF5](../curriculum/SEF/SEF5.md), O5, Modules 2–3, AS8/AS3/AS6 | Duplicate-ID defect repair, actual CLI and persistence tests, explicit module boundaries and compatibility | Preserve engineering quality rather than repeat an introductory modeling exercise |
| [SEF9](../curriculum/SEF/SEF9.md), O19, Module 5 and AS14 | Synthetic data inventory, collection purpose, exposure, authorized recipients, retention/deletion and privacy-preserving checks | Preserve accountable stewardship; object ownership or a foreign identifier is not authorization |
| [APP4](../curriculum/APP/APP4.md) | Entities, keys, functional dependencies, SQL, normalization, query plans, transactions, migrations and recovery | Retain role-level database engineering; no shared SQL or database-server requirement is implied |

The [Design Guide](../curriculum/DESIGN-GUIDE.md) requires capability-derived lessons and proportionate assessment. [CS2023](https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm) provides disciplinary context for data modeling and lifecycle literacy, not a claim that the proposed exercise satisfies its entire data-management knowledge area. Existing local record validation is substantial evidence but does not establish cross-entity relationship reasoning. The new assessable obligation requires an RFC, not an editorial correction.

## 3. Proposed change

### 3.1 Outcome and teaching sequence

Add `SEF2-O15`:

> Model a bounded domain using distinct entities, stable identifiers, attributes, relationships, cardinality and explicit integrity constraints; distinguish domain meaning from its in-memory or serialized representation, predict and verify valid and invalid related-record operations, and explain a bounded lifecycle decision without confusing record association or programming ownership with authority to access data.

Retain O1–O14 unchanged. In Module 9, after defining the user's command contract and before the CLI/domain/persistence separation lesson, insert one focused lesson:

- **Entities, relationships and data integrity** — Identify distinct entity types, attributes and stable identifiers in a small task-related domain; distinguish repeated display names from identity and a relationship from a copied label. Represent a one-to-many association using a small table, accessible textual model or equivalent, derive uniqueness, required-reference and cardinality rules, and predict an invalid reference or deletion before testing it. Compare a nested representation with separate ID-linked records and explain how both can express the same domain meaning. Use ordinary collections and existing validation, not SQL, formal relational algebra or a new framework.

Map O15 to Module 9. Retain the existing six lessons there and renumber them sequentially. No new lesson count target, module, prerequisite or required production feature.

### 3.2 Evidence in the existing persistent application assessment

Replace `SEF2-AS5` with successor `SEF2-AS9` (persistent command-line application and bounded data modeling). Preserve every predecessor outcome, Work, Criteria, Evidence and reviewer condition; add O15 and these clauses.

**Work:** Reuse the existing task domain in a small synthetic fixture with two entity types (for example, projects and tasks). State entity meaning, attributes, stable identifiers, the allowed cardinality and whether the relationship is required or optional. Use a compact text/table model and a few records including two related records for the same parent and a repeated display value with different IDs. Compare a nested representation and a separate identifier-linked representation and demonstrate one equivalent interpretation or round trip. Implement a small standard-library validator or bounded domain operation against the fixture, checking unique identifiers, relationship existence and the declared cardinality. Predict expected results independently before executing normal, duplicate-ID, invalid/missing reference and parent-deletion cases. Choose a coherent deletion policy, such as rejecting deletion of a still-referenced parent; demonstrate rejection without changing prior valid state, or explicitly demonstrate a valid alternative policy preserving all invariants. Explain which actor or policy decides whether a record may be retained, changed or deleted; no actual organizational authority, consent or privacy compliance may be invented. Reuse the AS4 validation and existing task-manager tests where relevant. This may be an isolated fixture using the same domain vocabulary and does not require modifying the task manager's persisted JSON format or public commands.

**Criteria:** The model accurately distinguishes entities, identifiers, attributes, associations and representation. A learner derives expected cardinality and reference constraints from the stated domain contract, not from the sample alone; repeated labels do not create accidental identity. The validator accepts valid related records and rejects a duplicate identity, an invalid required reference and a deletion or mutation violating the declared policy. Expected and observed results agree; rejected operations leave the valid input/state unchanged. The representation comparison preserves relevant meaning, and the lifecycle explanation distinguishes record association, in-process ownership and authorization. A reviewer supplies one unfamiliar small relation or deletion case and asks for a prediction and explanation before execution. Preserve every predecessor command, cross-process persistence, file-preservation, debugging and technical-defense requirement. No general relational-engine, privacy-law, production durability or complete authorization claim follows from this fixture.

**Evidence:** Add the compact domain model, constraint and deletion-policy table, synthetic records with stable identifiers and relationship references, representation comparison, independently predicted/observed cases, runnable standard-library fixture and tests, invalid-operation preservation evidence and reviewer challenge/response to the existing technical defense. No extra application, stand-alone exam, mandatory diagram tool, database account or additional portfolio.

### 3.3 Transfer and specialization boundaries

SEF2 precedes SEF11 and SEF5; its model must be comprehensible with basic collections, functions and validation. SEF11 later supplies formal finite relations and function properties; SEF5 supplies actual design and integrity regression evidence; SEF9 supplies accountable privacy, authorization and data lifecycle decisions. Preserve all three course contracts. SEF10 continues to verify genuine prerequisite completion and relevant transfer under [RFC 0003](0003-sef-academic-progression.md). Do not mandate unrelated relational features in its capstone or repeat SEF2's investigation. APP4 retains relational modeling, normalization, SQL and actual database-engine evidence. Broader shared DBMS/query scope, data engineering pipelines, distributed storage, governance and role-specific depth require separate evidence and decisions; they are not disposed of by this proposal.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain present contracts unchanged | No new workload | Individual-record validation does not require explicit cross-entity reasoning | Reject for this bounded gap |
| Add a common SQL/database course | Direct exposure to a database engine | New prerequisite, duplicated APP4 depth and additional tooling; not necessary to demonstrate this gap | Reject |
| Put all modeling in SEF11 | Strong mathematical basis | Mistakes formal relations for concrete domain practice and would require later preparation | Reject |
| Add a bounded fixture to SEF2's existing investigation | Direct observable model, constraints and invalid cases without a second project | Adds some preparation and reviewer effort | Prefer |

## 5. Impact assessment

Existing courses: SEF2 changes from 14 to 15 outcomes, 73 to 74 lessons, 11 modules and six summative assessments unchanged. SEF totals would change from 164 to 165 outcomes and retain 68 assessments and eleven courses. All 76 OEE courses and the prerequisite graph remain unchanged. No fixed design count is introduced. SEF11, SEF5, SEF9, SEF10 and specialist courses retain their current contracts.

Implementations: the authoritative course file and catalog, regression checks and active assessment references must reflect the successor ID. Consumers continue using versioned, released contracts; no automatic Toolkit release, downstream repin or historical fixture rewrite is authorized. No new schema or global conformance rule.

Evidence and readiness: current completion requires the added evidence only when the successor contract takes effect. Historic completion retains its assessed revision and must not be silently upgraded or revoked. No status, governance or licensing change. Estimate 1–2 focused hours of instruction and fixture practice, 1–2 hours of evidence/test work and 15–30 minutes of reviewer effort. These are unmeasured estimates; preserve the draft 10–12-week duration pending learner calibration.

## 6. Compatibility and transition

Preserve all 14 prior outcomes and six predecessor assessment contracts, including AS5's command, storage and error guarantees. Replace AS5 with AS9, update current AS8 and other active references discovered through repository traversal and preserve explicitly historical IDs. Do not require a schema migration in the original task manager. Check known current and immutable release references separately. Prior assessment IDs and release evidence remain attributable to their actual revision. Reuse prior evidence only after verifying it actually meets new criteria.

## 7. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Scope grows into a database project | One bounded two-entity fixture; no database server, SQL or production feature requirement |
| Added cognitive load | One focused lesson after command contract; reuse collections, validation and the existing domain |
| Duplicate identity or dangling references go unnoticed | Independent expected cases, explicit policy and negative tests with unchanged valid state |
| Association confused with permission | Distinguish identity, references, programming ownership and actual authorization; SEF9 owns stewardship |
| Premature coverage or readiness claims | Source validation, bounded feasibility and real learner/reviewer evidence remain distinct |

## 8. Validation plan

Compare all predecessor outcomes and assessment obligations exactly, accounting only for the successor identity and new clauses; check module mappings, lesson numbering, active references and catalog counts. Add regression checks for O15 coverage, retained prior obligations and negative removal of relationship, invalid reference and deletion/preservation criteria. Verify current-curriculum, SEF integrity, inventory, Markdown, links, public boundaries, DCO and applicable Toolkit/consumer checks on the implementation revision. Keep release fixtures intact.

Bounded synthetic feasibility check (2026-12-01): a locally executed Python standard-library fixture used two projects with the same display title and three tasks linked by stable project IDs. Seven assertions passed: valid related records, two tasks associated with one project, rejection of duplicate project ID, duplicate task ID, dangling project reference and a parent removal leaving references, and a JSON round-trip preserving valid related records. The check exercised a simple membership/uniqueness validator, not a full CLI, mutation API, authorization policy, learner assessment, independent review or timing trial. An implementation review must verify actual invalid-operation preservation and learner-facing instruction separately.

## 9. Open questions

Can actual beginners identify the domain constraints and compare representations without hidden mathematical prerequisites? Can the existing reviewer assess the additional evidence within the estimated time? Resolve using accessible actual learner/reviewer trials and criterion-level review, not source presence or the synthetic preflight alone.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/316#issuecomment-7317984360)
- **Rationale:** Observable concrete data modeling belongs in the existing SEF2 domain investigation; preserve prior technical obligations, stewardship and specialist database depth.
- **Conditions:** Separate recorded public decision and reviewed implementation; no release, repin or readiness promotion
- **Implementation pull request:** pending
