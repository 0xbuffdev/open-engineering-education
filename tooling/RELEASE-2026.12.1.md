# Curriculum 2026.12.1 release record

**Published on 13 December 2026.** [Download the signed curriculum](https://github.com/0xbuffdev/open-engineering-education/releases/tag/curriculum-2026.12.1). All 76 courses across five programs remain in draft. [Check which courses have new assessment IDs](#changes-since-2026111) before you start a new attempt. Use the [consumer instructions](RELEASE-CONSUMER.md) to verify and select this release. Keep work started on [2026.11.1](https://github.com/0xbuffdev/open-engineering-education/releases/tag/curriculum-2026.11.1) tied to its original lock and evidence.

## Source and scope

The selected [source commit](https://github.com/0xbuffdev/open-engineering-education/commit/527dbe6a96fa407d493c369d218e06d7906bbc3d) uses course format `v0.2.0`. It includes two changes to the draft specification. Each took effect when its implementation merged.

| Requirement | Effective revision |
| --- | --- |
| [RFC 0030](../rfcs/0030-assistance-and-learner-ownership.md) on permitted assistance and learner ownership | [`2eabfb49d132a2b3c90d70a8590278e378067c9b`](https://github.com/0xbuffdev/open-engineering-education/pull/374) |
| [RFC 0031](../rfcs/0031-accessibility-and-equivalent-assessment.md) on accessible and equivalent assessment routes | [`868bcbb9308bcbf54b95588ace0b8597207f3649`](https://github.com/0xbuffdev/open-engineering-education/pull/377) |

On 12 December the repository tags, GitHub releases, candidate run history and public release records showed no previous allocation of `2026.12.1`. The 13 December workflow used this ID for the source and bytes below. Do not reassign it, even after withdrawal.

## Verified release identity

| Field | Value |
| --- | --- |
| Published tag | `curriculum-2026.12.1` |
| Source commit | `527dbe6a96fa407d493c369d218e06d7906bbc3d` |
| SHA-256 of the exact archived `release.json` | `50f8483571894cfb296778d75f1a59acbf1c598826168716ffb8ded7d90c4a23` |
| SHA-256 of the uncompressed TAR | `79eceb82b706a0ace14ff16e1f010187eb47e7d86cc19738a248280f6665bda0` |
| TAR size | 3,973,120 bytes |
| Steward Ed25519 public key, DER SHA-256 | `0cbd8335bf39fab19b17a7bfaa33502d121d007fca4bddd5df0f43a9c814e2ef` |

The fingerprint comes from the [first release decision](RELEASE-DECISION.md). The steward confirmed that key when signing the reviewed archive. A public key or digest bundled with a download cannot establish trust on its own.

To verify a download, use the uncompressed `oee-curriculum-2026.12.1.tar` from the release assets. GitHub's automatic source archives have different contents. Download the matching `.attestation.json` and `.sig` files. Check the DER fingerprint of `oee-steward-ed25519-public.pem` against the independently approved value above.

From the OEE checkout, use [`python3 scripts/build-curriculum-release-archive.py verify`](../scripts/build-curriculum-release-archive.py). Supply the TAR with `--archive`, the **manifest** digest from the table with `--expected-manifest-sha256`, and the corresponding files with `--attestation`, `--signature` and `--trusted-public-key`. The [detached signature](RELEASE-ARCHIVE.md#detached-signature-and-trusted-key) covers the attestation, which identifies the release and both hashes. Verification works offline and does not depend on the wording of the GitHub release notes.

## Changes since 2026.11.1

The [source comparison](https://github.com/0xbuffdev/open-engineering-education/compare/curriculum-2026.11.1...527dbe6a96fa407d493c369d218e06d7906bbc3d) shows changes to all 76 courses. Course codes and prerequisites stayed the same. The curriculum now lists 29 more outcomes. The number of required assessments stayed at 456, but 30 IDs changed across 20 courses. Before reusing earlier work, check what the revised course asks you to demonstrate.

| Program | Courses | Previous outcomes | Revised outcomes | Required assessments | Courses with changed assessment IDs |
| --- | ---: | ---: | ---: | ---: | --- |
| SEF | 11 | 147 | 167 | 68 | SEF1, SEF2, SEF4, SEF5, SEF6, SEF7, SEF9, SEF10, SEF11 |
| APP | 21 | 315 | 320 | 132 | APP2, APP4, APP8, APP14, APP16, APP20 |
| SYS | 10 | 131 | 134 | 51 | SYS1, SYS4, SYS8 |
| AI | 20 | 437 | 438 | 144 | AI1, AI3 |
| SEC | 14 | 175 | 175 | 61 | None |
| Total | 76 | 1,205 | 1,234 | 456 | 20 courses |

For example, [revised SEF1](https://github.com/0xbuffdev/open-engineering-education/blob/527dbe6a96fa407d493c369d218e06d7906bbc3d/curriculum/SEF/SEF1.md) requires SEF1-O1 through SEF1-O8 and SEF1-AS1, SEF1-AS2 and SEF1-AS4. SEF1-AS4 replaces SEF1-AS3. Use at least two credible sources to explain a change in computing history. Relate it to your diagram or program trace and explain how the change could have helped people, limited access or caused harm. Include the comparison in your explanation of the model's limits.

Keep SEF1-AS3 attempts with `2026.11.1`. For December's course, Toolkit 0.3.0 returns `manual-resolution-required` and an empty `reviewedRanges`. Read the full course. The earlier line ranges and Workspace reading guide apply only to November's version.

## Verification evidence

- [Source CI](https://github.com/0xbuffdev/open-engineering-education/actions/runs/48962784139) passed on the selected commit. The inventory and validation jobs succeeded. The sign-off job runs only for pull requests.
- [Release validation](https://github.com/0xbuffdev/open-engineering-education/actions/runs/48962784086) passed all 23 jobs. Linux, macOS and Windows covered package installation, notices, manifests, canonical TARs, offline consumers and navigation. The installed package smoke used the earlier signed release. The candidate comparisons used a disposable identity.
- Two local Linux builds of the proposed ID produced identical canonical TARs. All 94 listed files matched the selected Git blobs, covering 84 curriculum files, seven specification files, `LICENSE`, `NOTICE` and `CITATION.cff`. The CC BY 4.0 text and attribution notices are unchanged. The manifest lists every course and catalog. All required assessments resolve within the included course documents.
- Local verification passed 457 regression tests, the source checks for all courses, SEF and APP catalog checks, 1,426 relative links and the public documentation boundary check.
- A disposable in-memory key exercised offline installation in an isolated store. The installer rejected an altered TAR, a different key and a second installation over the same digest. No production key was used.
- With Git absent from the command path, a locally built and installed Toolkit 0.3.0 wheel checked all 76 courses, rendered navigation for five catalogs and resolved 169 prerequisite edges. Course data, modules, coverage, outcomes and assessments matched the pinned source exports. The assessment contexts matched the installed documents and export digests.

## Official candidate comparison

[Run 49083334453](https://github.com/0xbuffdev/open-engineering-education/actions/runs/49083334453) ran on `main` at the selected source on 13 December 2026. All four jobs passed on the first attempt. Each build log reports the manifest and TAR digests above. The comparison job checked byte equality across all three systems.

| Job | Artifact ID | SHA-256 of the downloaded ZIP |
| --- | --- | --- |
| [Linux](https://github.com/0xbuffdev/open-engineering-education/actions/runs/49083334453/job/150983077417) | `16663067255` | `466ca2273b2b75840392a85e0c86a172b4d1646ab9505efcc07d018b602291a9` |
| [macOS](https://github.com/0xbuffdev/open-engineering-education/actions/runs/49083334453/job/150983077675) | `16663440583` | `5d042cb108c21da922eeae588ab4191075e69adf42c8b1566d9837a7bf19c26a` |
| [Windows](https://github.com/0xbuffdev/open-engineering-education/actions/runs/49083334453/job/150983077641) | `16663501091` | `7f9a0067e6f4f4095a45beed254ccdf5da28c005e4a2899db0840313e6dafc2f` |
| [Comparison](https://github.com/0xbuffdev/open-engineering-education/actions/runs/49083334453/job/150983486016) | `16663466201` | `b67c032385839b4c79e1ca6ea085ce74f809b56eff400664a29815f52ca3d4ff` |

Independent downloads matched GitHub's ZIP digests. The ZIP containers differ, but every copy of `curriculum.tar`, `manifest.sha256` and `audit.json` matched byte for byte. The TAR matched both local builds. Recomputing SHA-256 over the embedded `release.json` confirmed the manifest pin. The size and hash of each of its 94 files matched the archived bytes. The audit records `signed: false` and `publicationApproved: false`.

The [combined artifact](https://github.com/0xbuffdev/open-engineering-education/actions/runs/49083334453/artifacts/16663466201) is retained until 12 January 2027. Its name is `oee-curriculum-2026.12.1-unsigned-527dbe6a96fa407d493c369d218e06d7906bbc3d`. The steward signed the attestation for the uncompressed TAR. The SHA-256 of the canonical detached attestation is `e16cc969b4a2948f5ed659f2331bcb5f85365f96f2eaeeed7cf2f19911d14df0`.

A local rehearsal used these downloads, a disposable key and the exact [Toolkit 0.3.0](https://github.com/0xbuffdev/open-engineering-education/releases/tag/toolkit-v0.3.0) wheel bytes. Offline installation, all-course checks, navigation, SEF1 export and its assessment context matched the earlier results. The rehearsal rejected a changed audit, an unrelated key, altered archive bytes, a second installation and a changed signature download. The rehearsal simulated the GitHub operations. The following sections record the actual release.

## Steward signing and draft verification

On 13 December 2026 the steward approved the reviewed source and digests for signing and signed the detached attestation locally with the existing Ed25519 key. The public PEM matches the one distributed with `2026.11.1`. Its file hash differs from the fingerprint above because the fingerprint covers the DER encoding.

The steward's verification of the local files and the downloaded draft passed. It checked the signature, installation in a fresh store, rejection of altered bytes, a wrong key and an overwrite, all 76 courses, navigation, SEF1 export and assessment context. The checks used Toolkit 0.3.0. GitHub release ID `480202865` targets the pinned source. All six uploaded file sizes and SHA-256 digests agree with the signing output and the reconstructed checksum list.

| Asset | Bytes | SHA-256 |
| --- | ---: | --- |
| `CURRICULUM-SHA256SUMS.txt` | 482 | `02cf262447ec934363ccfa4f19739b1660438948cc5848c721e39701fb05ad11` |
| `oee-curriculum-2026.12.1.attestation.json` | 216 | `e16cc969b4a2948f5ed659f2331bcb5f85365f96f2eaeeed7cf2f19911d14df0` |
| `oee-curriculum-2026.12.1.sig` | 64 | `6959b879199194ca5e35cfae9a1c9d78deceeba68ad814f921d7cd5f1eb0ac19` |
| `oee-curriculum-2026.12.1.tar` | 3,973,120 | `79eceb82b706a0ace14ff16e1f010187eb47e7d86cc19738a248280f6665bda0` |
| `oee-steward-ed25519-public.pem` | 113 | `e1b726c8978bc9c1fed44baa099074d35260e17826628af483668bb45e83989f` |
| `RELEASE-EVIDENCE.txt` | 871 | `159b653f2d8c71afab0dbdaa751d6d3b3517aac05c4972d85b1735665143f51b` |

## Publication and consumer handoff

The steward authorized publication on 13 December 2026. GitHub published [release 480202865](https://github.com/0xbuffdev/open-engineering-education/releases/tag/curriculum-2026.12.1) at 08:05:27 UTC. The [published tag](https://github.com/0xbuffdev/open-engineering-education/tree/curriculum-2026.12.1) resolves directly to the reviewed source commit. All six public asset IDs, names, sizes and SHA-256 digests matched the verified draft.

The steward downloaded all six assets after publication and repeated the verification in a separate run. Both checks matched the signed files byte for byte and passed signature verification, offline installation, rejection tests, all-course validation, navigation, SEF1 export and assessment context.

Use the [reviewed lock](RELEASE-CONSUMER.md#reviewed-release-lock) for new consumers selecting this release. Workspace maintainers should independently verify the release and review the revised SEF1 course before changing defaults or attaching resources. Existing projects retain their selected version.

[GitHub release metadata](https://api.github.com/repos/0xbuffdev/open-engineering-education/releases/480202865) reported `immutable: false` at publication. The project requires these bytes and the tag to remain unchanged. Verify the signature and pinned hashes on every download. Corrections to the signed curriculum require a new release ID.
