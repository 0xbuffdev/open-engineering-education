# RFC 0017 — Versioned standards and evidence literacy in SEF

- **Status:** `accepted`
- **Author:** 0xBUFF (proposal prepared for steward review)
- **Created:** 2026-12-01
- **Last updated:** 2026-12-01
- **Related issue:** none
- **Affected specification version:** `v0.2.0` (course contracts only)

## 1. Summary

Make interpretation of versioned technical standards and supporting evidence an observable common professional competency in SEF9. Extend the existing focused CSV patch review with a concise source-to-claim comparison and bounded verification using its existing defect and regression evidence. Retain the domain-specific standards and actual portability work in SEF3, SEF6 and SEF7. No standalone standards course, certification exam or separate project.

## 2. Problem

At [reviewed source a83eac340bd16](https://github.com/0xbuffdev/open-engineering-education/tree/a83eac340bd16dc44302cc850ad5d41ad153cfbb):

| Owner | Existing evidence | Remaining boundary |
| --- | --- | --- |
| [SEF9](../curriculum/SEF/SEF9.md), O6, Module 6 and AS10 | Published review checklist, observed defect, actionable feedback, patch repair, independent reviewer and authorization evidence | No explicit required source-authority comparison, version/section pin, normative applicability, exception analysis or bounded source-to-test claim |
| [SEF3](../curriculum/SEF/SEF3.md), O13 and AS7 | POSIX.1-2024 versus installed shell and utility behavior; actual portable and nonportable cases | Preserve specific shell compatibility evidence |
| [SEF6](../curriculum/SEF/SEF6.md), C11 semantics and diagnostic assessment | Defined/unspecified/implementation-defined/undefined behavior, tool versions, compiler observations and limitations | Preserve actual C reasoning; compiler success is not conformance |
| [SEF7](../curriculum/SEF/SEF7.md), standards and safety limits, Modules 1 and 7 | POSIX edition versus Linux/libc behavior, close interruption caveat, versioned trace provenance | Preserve system-interface evidence and target-specific limitations |
| [SEF5](../curriculum/SEF/SEF5.md), AS9 | Actual maintenance request, deprecated API/version evidence and tested migration | Preserve engineering maintenance rather than duplicate it |

The [Design Guide](../curriculum/DESIGN-GUIDE.md) requires capability-derived design and proportional assessment. OEE itself distinguishes normative [Course Format](../spec/course-format.md) from non-normative editorial guidance. An observed pass, an informative RFC, vendor documentation and an adopted local requirement have different authority. SEF9's existing O6 review standard is meaningful, but a review checklist can be applied without demonstrating interpretation of those differences. SEF9 follows SEF5; SEF3, SEF6 and SEF7 are not its prerequisites. Do not assume their completion or require their mechanisms for the new exercise.

## 3. Proposed change

### 3.1 Outcome and instructional preparation

Add `SEF9-O28`:

> Interpret a bounded versioned technical specification or standard and supporting implementation documentation, identify their authority, applicability, requirement levels and exceptions, derive independently verifiable acceptance conditions, and justify a limited engineering claim or qualified hold decision using observed evidence without implying untested conformance.

Retain O1–O27 unchanged. In Module 6, immediately after **Review standard and focused patch** and before the existing defect reproduction lesson, insert one focused lesson:

- **Versioned specifications, authority and evidence** — Identify the issuing body, publication category/status, applicable edition or revision, section and relevant updates or errata; distinguish normative requirements, recommendations, permissions, informative descriptions and implementation documentation using the source's own conventions. Apply a stated project profile to a synthetic CSV example, identify one permitted alternative or non-applicable clause, derive expected behavior before running the fixture and distinguish an observed test result from a universal compliance claim. Explain why version-specific implementation documentation and an observed behavior cannot override a binding requirement unless the applicable decision process permits an exception. No prerequisite on parallel systems courses or formal certification.

Map O28 to Module 6. Retain all ten predecessor lessons, renumber sequentially, and add a corresponding row to the existing professional capability crosswalk. No new module or unrelated assessment.

### 3.2 Evidence in the existing review

Replace `SEF9-AS10` with successor `SEF9-AS16` (focused peer code review, authorization, standards interpretation and regression repair). Preserve all predecessor outcomes, Work, Criteria, Evidence and independent review conditions; add O28 and these clauses.

**Work:** Integrate a short standards interpretation into the same CSV patch review, reusing the existing failing and repaired fixtures where relevant. Consult an attributable versioned primary technical source and relevant versioned implementation documentation. For example, use [RFC 4180, section 2](https://www.rfc-editor.org/rfc/rfc4180) and the applicable Python `csv` library documentation, with an explicitly adopted local export contract specifying the relevant CSV profile. Identify the source publisher, status/category, edition or revision, section, relevant updates or errata (or honestly record unavailable information), implementation version and target assumptions. Distinguish normative obligations under the applicable source, recommendations, informative text, permitted alternatives and implementation behavior; do not infer that every RFC is an Internet standard or that every capitalized word is a requirement. Record at least one applicable requirement adopted by the project and one permitted alternative, non-applicable clause or justified exception/hold. Derive independent expected bytes or equivalent observable behavior for one valid and one violating case, run the existing defect/repaired fixture against those expectations, and record the limited claim and any divergence. Reuse the existing review and peer response; an independent reviewer challenges one source interpretation or applicability decision. A concise text table embedded in the review suffices. Lawfully supplied accessible source excerpts with provenance and locators are acceptable when offline.

**Criteria:** The relevant edition and source authority are accurately identified, including the distinction between binding project requirements and informative descriptions or vendor guidance. The learner uses the source's stated interpretation conventions rather than applying BCP 14 mechanically to all documents. The adopted requirement and alternative/exception follow the actual text and target context, not merely a library default or a blog. Expected results are independently derived before execution; observed valid and violating results support the bounded claim, and unresolved divergence leads to a qualified limitation, correction or hold rather than fabricated compliance. The reviewer can trace the interpretation to the source section, implementation version, project contract and actual test evidence, challenge it and inspect the response. Preserve the existing three actionable comments, substantive defect repair, authorization fixture and independent reviewer obligations. Do not claim complete standards conformity, security, legal compliance or certification from a bounded check.

**Evidence:** Include the compact source/edition/section/status and applicability table, project profile and rationale, adopted requirement and permitted alternative/exception, independent expected/observed case table with commands, environment and actual version, before/after patch and regression pointers, qualified claim/limitations and independent reviewer challenge/response within the existing review record. No separate essay, paid standard, hosted account or new application.

### 3.3 Ownership and transfer

SEF9 owns cross-source professional interpretation and review. Preserve SEF3's shell standards edition and utility evidence, SEF6's C11 semantics and diagnostic distinction, SEF7's POSIX/Linux boundary and SEF5's actual maintenance evidence unchanged. A later SEF10 defense may cite relevant prior evidence but does not mandate an additional standards investigation or unrelated feature. Specialist programs retain their role-specific protocol, database, accessibility, security and governance requirements. No prerequisite graph, global specification, conformance rubric or readiness rule changes.

## 4. Alternatives considered

| Alternative | Advantages | Disadvantages | Decision |
| --- | --- | --- | --- |
| Retain existing distributed technical practice only | No new workload | Does not ensure common source-authority and applicability reasoning | Reject for the bounded gap |
| Create a standalone standards/compliance course | Broad coverage | Duplicates domain-specific instruction and introduces unjustified breadth | Reject |
| Require standards comparison in each technical course | Repeated contexts | Repetition without a distinct new competency; imposes parallel prerequisites if combined early | Reject |
| Integrate a source-to-claim check in SEF9's existing review | Direct, independently inspectable evidence using familiar CSV work | Some added reading, analysis and reviewer time | Prefer |

## 5. Impact assessment

SEF9 would publish 28 rather than 27 outcomes, 93 rather than 92 lessons, nine modules and eight required assessments unchanged. SEF would publish 166 outcomes and retain 68 assessments across eleven courses; all 76 OEE courses and the prerequisite graph remain unchanged. These counts describe the proposed change, not design targets.

The course remains `draft`; the existing 10–12-week planning range has not been calibrated and its adequacy is not assumed. Estimate an additional 1–2 focused hours for source interpretation and practice, 1–2 hours for integrated evidence and 15–30 minutes of independent reviewer effort. These are unmeasured estimates on top of the cumulative increments already recorded in SEF9. Assess actual workload and review congestion; if the real activity is too demanding, adjust the instructional decomposition and pacing rather than remove essential competencies. No certification, licensing or global conformance change; consumers continue using versioned course contracts.

## 6. Compatibility and transition

Preserve all 27 prior outcome statements and eight predecessor assessments, including AS10's defect and authorization obligations. Add O28, replace AS10 with AS16, reconcile current crosswalk and AS14 reuse references and all discovered current tests/references. Keep revision-scoped historical AS10 references and immutable release fixtures. Previous assessed completion remains attributable to its assessed revision; O28 requires actual matching evidence rather than automatic credit or revocation. No release or consumer repin is authorized.

## 7. Risks and mitigation

| Risk | Mitigation |
| --- | --- |
| Confusing all RFCs with binding standards | Check document category, applicability, updates and the adopted project profile |
| Mechanical keyword interpretation | Apply each source's own conventions; BCP 14 does not define every document's normative language |
| Circular evidence | Derive expected behavior independently from the adopted contract and retain actual red/green observations |
| Overclaiming certification or universal portability | Limit claims to the examined clause, fixture and environment |
| Added burden or inaccessible standards | Use short public sources or lawfully supplied accessible excerpts, the same patch and reviewer; measure workload |

## 8. Validation plan

Compare all predecessor outcome statements and assessment obligations exactly after accounting for successor references and additions. Verify new outcome mapping, lesson sequence, crosswalk, active references and actual catalog counts. Update existing regressions and add a negative test for omitted source authority, version/applicability, independent expected results and reviewer challenge. Run applicable curriculum, inventory, links, Markdown, public-boundary, DCO and Toolkit/consumer checks on the implementation revision.

### Bounded source and execution preflight (2026-12-01)

- [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), October 2005, is Informational. Section 2 describes CSV record endings, optional headers, enclosing special-character fields and doubled internal quotes. [RFC 7111](https://www.rfc-editor.org/rfc/rfc7111), January 2014, updates RFC 4180 for URI fragments and media-type registration; it does not make URI handling necessary for this local serialization fixture.
- [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), May 2017, clarifies BCP 14 conventions. Normative text need not contain capitalized keywords; the source's applicability and conventions matter. Do not retrofit the BCP 14 keyword convention onto RFC 4180.
- [Python 3.13 csv documentation](https://docs.python.org/3.13/library/csv.html) documents configurable dialects, not an assurance that arbitrary CSV matches RFC 4180. The example local profile adopts comma delimiters, double-quote escaping, CRLF record separators, a required header and ASCII synthetic data. A final CRLF is optional in the RFC description but is required by this example profile. The profile is a teaching fixture, not a new universal rule for every SEF9 CSV submission.
- Executed CPython 3.13.5 using standard-library `csv` and `io.StringIO(newline="")`. Four assertions passed: exact independently constructed CSV string for a header and three rows containing a comma, a quote and embedded CRLF; exact decoded row equality; naïve comma-joining differs from expected serialization; decoding that naïve output does not recover the input rows. This is an actual local bounded preflight, not proof of arbitrary CSV interoperability, the full learner patch, independent academic acceptance or measured time.

## 9. Open questions

Can learners accurately separate source status, applicability and observed behavior without prior C/POSIX study? Does the added source review fit existing Module 6 and peer-review time? Resolve using actual learner and reviewer evidence, not the source check or synthetic preflight alone.

## 10. Decision

- **Decision:** Accepted for bounded implementation
- **Decision date:** 2026-12-01
- **Decision-maker:** OEE steward, under [recorded delegated authority](https://github.com/0xbuffdev/open-engineering-education/pull/318#issuecomment-7319215987)
- **Rationale:** Explicit source authority, applicability and bounded claim verification complement existing domain-specific technical evidence without duplicating it; retain all prior professional review and authorization obligations.
- **Conditions:** Separate public decision and reviewed implementation; no release, repin, readiness promotion or audit closure
- **Implementation pull request:** pending
