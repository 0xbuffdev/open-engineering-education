# Program 5 — SEC: Security Engineering

> [OEE curriculum](../README.md) · [Specification](../../spec/README.md) · Previous: [AI](../AI/README.md)

## Overview

Security Engineering teaches learners to investigate and improve the security of software and the systems that run it. The sequence begins with threat modeling and application security, then develops native-code investigation, network controls, cryptography, cloud workload security and incident response. Later courses cover enterprise identity, endpoint defense, vulnerability management, security architecture and data privacy.

Work is performed on owned or explicitly authorized systems and controlled training fixtures. Learners execute checks and repairs in free local environments where possible. For controls that require unavailable infrastructure, they analyze identified reference evidence and state what they could not execute. A written policy or a passing scan is never enough to establish that a control worked.

## Prerequisites

[SEF10](../SEF/SEF10.md) is required for SEC1. It verifies the shared computing, language, native execution, systems, security and professional foundations. [SEC2](SEC2.md) also requires [APP1](../APP/APP1.md) for web and Internet fundamentals, not a complete authenticated backend. The catalog lists each course's direct prerequisites; earlier required preparation is inherited through the course sequence. The relevant SEC courses teach bounded application, native, cryptographic and operational preparation before assessing security controls. No complete APP, SYS or AI program is an additional entry requirement.

## Learning outcomes

Graduates can:

- Identify assets and trust boundaries, develop realistic abuse cases, and turn risk decisions into testable security requirements. Consider legitimate users, false denial and accessible recovery alongside protection.
- Reproduce and repair web and API vulnerabilities, including authorization changes during long-lived WebSocket connections and confidential server-push events. Distinguish input safety from resource authority and verify permitted and prohibited effects on protected records after the fix.
- Investigate native memory and binary weaknesses using bounded coverage-guided testing, diagnostic evidence and secure repair. Explain what a crash or runtime mitigation can and cannot prove.
- Assess reachable services, network policies, DNSSEC and DNS protective policy, TLS trust and host permissions. Distinguish link attachment, routed filtering and application authority, and verify intended access and failures with safe tests.
- Use established cryptographic libraries for authenticated records, signatures, password protection, KDFs and a real two-party vetted-library key agreement. Verify expected peer identity, context binding, key lifecycle and rejection behavior.
- Test container runtime boundaries, cloud workload identity, delivery and artifact provenance, and Kubernetes orchestration RBAC, admission and pod-network policy. Distinguish an executed control from a source-attributed policy or trace.
- Evaluate enterprise authentication, federation, privileged access, account provisioning, permission changes and effective session or entitlement revocation.
- Review Linux endpoint privileges and execution controls and interpret authentic Windows policy and event evidence. Check sensor coverage, configuration changes and recovery without claiming enforcement that was not tested.
- Maintain an accurate asset and software exposure record, resolve advisory affectedness, prioritize vulnerability treatment and verify patch or containment effects. Record owners, exceptions and unresolved risk.
- Design multi-component protection requirements, assign controls to their actual authority points, and support security architecture decisions with independent failure and protected-state evidence, including stale authority, retries and uncertain effects.
- Track personal and sensitive data through primary storage, derived copies, logs, exports and backups. Apply purpose and recipient controls, test deletion and restore restrictions, and qualify privacy and reidentification claims.
- Implement and test useful security telemetry, investigate evidence from authorized incidents, and verify proportionate containment and recovery.
- Assess model-mediated systems within authorized scope, distinguish training, inference, retrieval and trusted action risks, and verify real local protection effects with actual or authentic model evidence where required. Report findings and limitations that developers and accountable owners can act on.
- Complete an independently reproducible security assessment of an actual interacting cross-boundary control path, including a material correction or justified restriction, tested detection and recovery, an accountable risk decision and an individual technical defense.

## Graduate competence and assessment ownership

The fourteen required courses contain **175 learning outcomes and 61 required summative assessments**. Each course owns its published completion requirements. This map identifies the current assessment contracts; it adds no graduation obligation or claim of verified competency coverage.

| Capability | Primary owner | Current summative evidence |
| --- | --- | --- |
| Threat modeling and risk treatment | [SEC1](SEC1.md) | SEC1-AS1, SEC1-AS2, SEC1-AS3 |
| Web/API security and protected-state verification | [SEC2](SEC2.md) | SEC2-AS1, SEC2-AS2, SEC2-AS3, SEC2-AS4, SEC2-AS5 |
| Native memory and binary security | [SEC3](SEC3.md) | SEC3-AS1, SEC3-AS2, SEC3-AS3, SEC3-AS4 |
| Network and infrastructure control assurance | [SEC4](SEC4.md) | SEC4-AS1, SEC4-AS2, SEC4-AS3, SEC4-AS4 |
| Applied cryptography and protocol trust | [SEC5](SEC5.md) | SEC5-AS1, SEC5-AS2, SEC5-AS3, SEC5-AS4 |
| Cloud workload, container and supply-chain security | [SEC6](SEC6.md) | SEC6-AS1, SEC6-AS2, SEC6-AS3, SEC6-AS4 |
| Detection, host evidence and incident response | [SEC7](SEC7.md) | SEC7-AS1, SEC7-AS2, SEC7-AS3, SEC7-AS4 |
| Model-mediated security and authorized assessment | [SEC8](SEC8.md) | SEC8-AS1, SEC8-AS2, SEC8-AS3, SEC8-AS4 |
| Enterprise identity and access lifecycle | [SEC10](SEC10.md) | SEC10-AS1, SEC10-AS2, SEC10-AS3, SEC10-AS4 |
| Endpoint and platform defense | [SEC11](SEC11.md) | SEC11-AS1, SEC11-AS2, SEC11-AS3, SEC11-AS4, SEC11-AS5 |
| Exposure, affectedness and verified remediation | [SEC12](SEC12.md) | SEC12-AS1, SEC12-AS2, SEC12-AS3, SEC12-AS4, SEC12-AS5 |
| Multi-component architecture and control assurance | [SEC13](SEC13.md) | SEC13-AS1, SEC13-AS2, SEC13-AS3, SEC13-AS4, SEC13-AS5 |
| Data protection, privacy and lifecycle | [SEC14](SEC14.md) | SEC14-AS1, SEC14-AS2, SEC14-AS3, SEC14-AS4, SEC14-AS5 |
| Integrated security assessment and independent defense | [SEC9](SEC9.md) | SEC9-AS1, SEC9-AS2, SEC9-AS3, SEC9-AS4, SEC9-AS5 |

## Program completion standard

Graduation has two independently reviewable decisions. The first requires verified assessed completion of every required core course from SEC1 through SEC8, SEC10, SEC11, SEC12, SEC13 and SEC14 before admission to SEC9. Each course decision must identify its revision and inspectable evidence.

The second decision assesses all SEC9 outcomes and summative requirements through one cumulative project and an individual technical defense. A completed capstone does not replace missing prerequisite mastery. Completing the prerequisite courses does not replace the capstone.

## Courses

| Course | Title | Duration | Prerequisites | Type |
| --- | --- | --- | --- | --- |
| [SEC1](SEC1.md) | Security Foundations & Threat Modeling | 7–10 weeks | SEF10 | `course` |
| [SEC2](SEC2.md) | Web & Application Security | 12–16 weeks | SEC1, APP1 | `course` |
| [SEC3](SEC3.md) | Systems & Binary Security | 10–14 weeks | SEC1 | `course` |
| [SEC4](SEC4.md) | Network & Infrastructure Security | 12–16 weeks | SEC2 | `course` |
| [SEC5](SEC5.md) | Applied Cryptography & Secure Protocols | 12–16 weeks | SEC1 | `course` |
| [SEC6](SEC6.md) | Cloud, Containers & Identity Security | 16–20 weeks | SEC4 | `course` |
| [SEC7](SEC7.md) | Detection, Incident Response & Threat Hunting | 12–16 weeks | SEC6 | `course` |
| [SEC8](SEC8.md) | AI Security & Authorized Red Teaming | 12–16 weeks | SEC7 | `course` |
| [SEC10](SEC10.md) | Enterprise Identity & Access Security | 14–18 weeks | SEC4 | `course` |
| [SEC11](SEC11.md) | Endpoint & Platform Defense | 14–18 weeks | SEC7, SEC10 | `course` |
| [SEC12](SEC12.md) | Vulnerability & Exposure Management | 12–16 weeks | SEC11 | `course` |
| [SEC13](SEC13.md) | Security Architecture & Control Assurance | 14–18 weeks | SEC6, SEC10 | `course` |
| [SEC14](SEC14.md) | Data Security & Privacy Engineering | 14–18 weeks | SEC5, SEC13 | `course` |
| [SEC9](SEC9.md) | Security Engineering Capstone | 14–18 weeks | SEC1–SEC8, SEC10, SEC11, SEC12, SEC13, SEC14 | `project` |

The catalog records direct prerequisites. Earlier required courses remain part of the preparation inherited through those links. SEC9 independently checks the completion evidence for every core predecessor.

## Workload and pacing

Adding the published durations and course-specific weekly workload estimates gives **175–230 course-weeks**, or approximately **1,750–3,184 focused hours**, for SEC alone. APP1 adds 12–16 weeks and approximately 120–240 hours. Including all eleven SEF courses once gives 26 distinct courses, **302–389 course-weeks**, or approximately **3,020–5,569 focused hours**, using SEF's published program-level estimate. These are additive planning estimates, not measured effort, elapsed graduation time or a fixed passing threshold.

SEC1 and APP1 can proceed after SEF10. SEC3 and SEC5 branch from SEC1; SEC2 requires both SEC1 and APP1. SEC4 leads to SEC6 and SEC10; SEC6 leads to SEC7 and SEC8. SEC11 follows SEC7 and SEC10, then SEC12. SEC13 follows SEC6 and SEC10; SEC14 follows SEC5 and SEC13. Parallel branches may share limited learner resources or reviewer capacity. Every required predecessor remains independently assessed before SEC9.

## Specialization and evidence boundaries

The required route remains unified. Application security, infrastructure and identity, incident response, exposure management and privacy/assurance are overlapping responsibilities, not shorter graduation routes. Advanced binary and forensic investigation, wired/wireless infrastructure, formal program analysis, and physical device or firmware assurance are distinct possible specializations, not added required courses. Interpreting genuine device or platform evidence does not establish hands-on administration, physical sanitization, firmware certification or universal legal compliance.

Use free, controlled environments and lawful authentic reference evidence where the individual course permits it. Actual local execution, acquisition, protected-state checks and recovery remain required wherever specified. No paid cloud account, physical device purchase or live third-party target is universally required. Resource acquisition, accessibility, reviewer availability and actual learner workload require empirical verification; a supplied trace or simulation cannot substitute for a required real effect. Reuse eligible artifacts where the criteria are satisfied, with separate evidence for new integration and unfamiliar defense.

## Study, assessment and readiness

Each course file publishes its learning outcomes, instructional sequence and required assessment evidence. Learners can organize their work in [OEE Workspace](https://github.com/0xbuffdev/oee-workspace) or an environment they control. The [OEE specification](../../spec/README.md) defines the shared completion requirements.

**All fourteen SEC courses have educational status `draft`.** Source checks and academic review do not establish learner-tested effectiveness, professional certification, accreditation or independent OEE conformance. Promotion to `tested` or `verified` requires the evidence described in [Status Labels](../../spec/status-labels.md).
