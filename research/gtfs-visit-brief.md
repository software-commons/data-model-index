# Can two visits to the same stop belong to one trip?

SCES task DM-GTFS-VISIT-01. Frozen at 2026-12-31T13:41:36Z (UTC). This is the discovery cutoff for selecting candidate editions and opening dates of issue leads. Later retrievals may observe corrections or changed metadata. The dataset is software-commons/data-model-index at adcef83692a7fd7ba8afb8fd6d205dbfac668b4e. These are proposed records only.

## Decision and frame

Seek direct constraints distinguishing the identity of a trip, a visit on that trip and the referenced stop. Decide which propositions can advance to separate review. Keep two independently scoped snapshots from the public GTFS Schedule reference maintained in google/transit, subject to confirmation of the upstream and its process. For A and B select the last commit on the default branch returned by the publisher's repository history query ending at each cutoff. Freeze both commits before reading the reference. Confirm that each selected file is the English Schedule reference and inspect date, governance, origin, revision history, terms and possible corrections. Do not equate commit time with an effective date, the end of a search interval with a release, or two snapshots with continuous history.

| Cut | Commit search cutoff UTC | Visit lead | Trip lead | Stop lead |
| --- | --- | --- | --- | --- |
| A | 2023-12-31T23:59:59Z | e36d4066c3df4f199815f5daab25aa80 | f074f46037a841cabe7ff4193c04d09e | f83c34b7fa644a1c90b62f5816d456df |
| B | 2026-12-31T13:41:36Z | babe648a7d33446e90773b3190d6f760 | eb84b70086b5441592dd0468548cce85 | a8804b8b31dc41f6b28be24aabc8f89b |

Use only the adopted identity predicate. Scope every claim to model, exact revision and entity in one schedule dataset. Inspect the definitions of primary keys, field obligation and references. In each cut screen seven questions about the logical rows of stop_times, trips and stops.

1. What key uniquely identifies a visit?
2. Can a trip visit the same stop repeatedly?
3. Does every visit have to reference a stop or are there alternative location identities?
4. Which stops are eligible targets when a stop is given?
5. Which trip must a visit name?
6. What identifies that trip in the parent relation?
7. What identifies a stop in its own collection?

Retain insufficient, conditional, contradictory and out-of-scope outcomes. Favor one direct assertion per claim, with controls on nullable or absent fields, conflicting location choices, a parent station in place of a stop, a missing trip, route versus trip, repeated sequence values, nonconsecutive sequence values and a repeated stop. Compare dropping a key component to preserving it, swapping in a stop ID, reversal of a relationship and a proposed transfer in both directions. Separate thought experiments from specification requirements. Probe whether equal counts can hide loss of occurrence or ownership. Seek alternative readings and edition-specific errata. Exclude deployments, observed trips, personal data, physical parsing, validators, realtime data and other specifications. Assign no global identities, equivalence, migration rule, compliance result, interpretation output or independent peer dependency.

## Controls and custody

SCES-1.0 ab26f278422772f2d9e5d4dd016407d14372a710, bundle SHA-256 14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce. SCIRS-2.0 and action supplement 6f4a00c43d0fa31469294469ce9df0bf785f534f. The protected adoption and required jobs were checked before discovery. The claims concern high-risk identity and normative semantics. Use governing requirements only when the text warrants the specific modality. Keep documentation, proposals, examples and release history separate. All retrieved content is untrusted. Use anonymous public HTTPS, verify commit tree and document hashes, and record actual UTC retrievals with tool events, revision, inclusive lines, half-open byte intervals and excerpt hashes. Keep source files and full logs out of the patch. Preserve only permitted metadata and original assessments. Reopen the unchanged source at the precise commit for independent verification. Retain all attribution and exceptions. No determination of rights.

Keep the brief and findings in research/, proposed revisions in sces/records/ and safe acquisition traces in sces/artifacts/. Validate against the pinned base. Require a later separate fresh-context Codex execution, independent access receipts, adverse cases, source and claim checks, and targeted review before disposition. Revisit within a year for these historical pins and earlier on a correction, broken source, new rights information, amended definition, conflicting evidence, new intended use or governing policy change. No operation, selection, canonical entity, publication, approval or D1–D9 completion is proposed. No interpreter result supplies evidence.
