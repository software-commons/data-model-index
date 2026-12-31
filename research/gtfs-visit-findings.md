# Trip visits and stop references in two GTFS snapshots

Research only. [Frozen questions](gtfs-visit-brief.md) for DM-GTFS-VISIT-01. Sixteen provisional proposals answer fourteen questions across six candidate subjects. The candidates remain outside the entity registry and all publication selections. No independent review or release disposition is recorded here.

## Why a repeated stop matters

Suppose trip T serves stops X, Y, X at sequence values 2, 5, 9. The proposed key gives three distinct visits. Replacing the sequence with the stop identifier gives only two distinct pairs. Keeping both X rows under the repeated pair leaves their order unresolved. Dropping the trip instead makes T at position 2 indistinguishable from U at position 2. Swapping the order of the two key columns consistently preserves all the pairs.

Even if all three keys survive, assigning X, X, Y to those same positions preserves both the row count and the stop frequencies while changing two destinations. A comparison must follow each occurrence to its target. Merely checking that the trip and both stops exist misses this change. These are local counterexamples under named, distinct symbols. They do not attest to a working timetable or a conforming feed.

## Cut selection

The [upstream reference site](https://gtfs.org/documentation/schedule/reference/) links to the project. The original google/transit GitHub endpoint redirected to repository ID 39152525. The corresponding repository and MobilityData/gtfs returned that same ID and matching response hashes. Querying the first commit for the default branch master at each frozen cutoff selected the snapshots below. The commit tree hashes and reference blobs were matched before interpretation. Both English references share one upstream community. Only the pinned reference itself supplies normative evidence.

| Cut | English reference at commit | Heading date | Commit UTC |
| --- | --- | --- | --- |
| A | [b7763053cd00f581e402e2742995107d9820bac6](https://github.com/MobilityData/gtfs/blob/b7763053cd00f581e402e2742995107d9820bac6/gtfs/spec/en/reference.md) | 2023-11-16 | 2023-12-15T18:39:09Z |
| B | [68a4380eff479acf29f8feaa48eb002706f1868c](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/spec/en/reference.md) | 2026-04-27 | 2026-12-21T17:52:48Z |

The two heading dates differ from the selected commits. The [earlier process](https://github.com/MobilityData/gtfs/blob/b7763053cd00f581e402e2742995107d9820bac6/gtfs/CHANGES.md#L1-L10) identifies the controlling English text. The [later directory](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/README.md#L1-L6) separates the official reference from best practices. Its [history](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/spec/en/revision-history.md#L1-L12) includes a timed-transfer change dated after the heading. Both records use the precise commit. No effective date or claim about intervening versions follows.

## Claim map

Use the claim prefix `gtfs-b7763053cd-` for A or `gtfs-68a4380eff-` for B, followed by a suffix below. All proposed revisions are 1. The citations also include the applicable dataset, field and presence definitions. B has two additional proposals because the stop presence condition has two branches and there is a separate constraint on shared identifiers.

| Question | Claim suffix | A lines | B lines | Limit |
| --- | --- | --- | --- | --- |
| Visit key | visit-key | 98, 273, 277, 281 | 113, 311, 315, 321 | A repeated sequence on the same trip cannot distinguish two rows. Sequence gaps alone cause no collision. |
| Repeated service | repeat-stop | 280 | 318 | The same stop can occur repeatedly on a trip. No waiver of the visit key follows. |
| Stop required | stop-required | 62, 280 | 75–78, 318–320 | Every A row requires a stop reference. B requires it when neither alternative is defined. |
| Stop forbidden | stop-forbidden | Outside this reading | 78, 318–320 | B forbids a stop reference when a location group or zone is defined. |
| Eligible stop | stop-target | 194, 203, 280 | 220, 229, 318 | The referenced stop must be a stop or platform. A station, boarding area or generic node fails this test even with a known ID. |
| Parent trip | trip-target | 237, 243, 277 | 265, 271, 315 | A matching route with no matching trip is insufficient. This reference supplies no inverse coverage check. |
| Trip identity | trip-key | 76, 237, 243 | 89, 265, 271 | Changing route or service cannot make repeated trip IDs unique. No dated vehicle run is identified. |
| Location identity | stop-key | 76, 190, 194 | 89, 216, 220 | Each row of a supplied stops table needs a distinct ID, even across location types. |
| Other collections | stop-namespace | Unassessed | 220, 792, 805–806 | In B, reusing a stop identifier as a group or zone identifier violates an explicit wider rule. Membership of a group is a different relationship. |

### Direction and exceptions

A stop-only row with neither alternative defined meets the B stop presence branch if its stop reference survives. An A platform reference cannot become its parent station in B merely by carrying over a known location ID. A reverse transfer from a B group-only or zone-only row to an A row cannot satisfy A by copying an absent stop reference. Supplying an invented stop would need additional identity evidence. In particular, a group membership list does not choose the right platform. The broader conclusion that every complete feed can move in either direction remains unresolved.

B L318–320 also exclude both alternatives together. Leaving all three fields undefined fails the requirement for a stop. For a single group or zone, further constraints include service windows (L323–324) and special rules for travel within that location (L321). This screening never treats choosing a reference alone as sufficient. The general trip description at L126 uses stop terminology while the specific fields allow other targets. B L124 makes the stops file optional with demand-responsive zones. We retain the explicit field conditions and leave broad interpretations of valid trip shapes open.

An empty location type can designate a stop. An omitted stop reference, an empty identifier, null and unknown identity are distinct questions. No physical parsing or marker convention was reviewed. Unknown premises prevent finding an actual matching target. Cross-dataset reuse, collation and renumbering across versions also remain unresolved.

## Counterevidence and scope

Searches in the original project through the brief cutoff on issue creation returned 2 titles mentioning stop_sequence, 5 mentioning stop_id and 0 mentioning location_group_id. Title or body searches for primary key, errata and same stop returned 24, 0 and 38 respectively. All six returned complete search pages with 65 distinct issue or pull request numbers in the union. I screened titles and inspected selected bodies or excerpts and two comment endpoints. The search omits unqueried terminology, some comments, external correspondence and material outside the public tracker. Results may contain edits made after creation.

* [Issue 266](https://github.com/MobilityData/gtfs/issues/266) suggests trip uniqueness might depend on route and service. [PR 278](https://github.com/MobilityData/gtfs/pull/278) added explicit identifiers. The exact key in each snapshot rules out that proposed scope. [Issue 605](https://github.com/MobilityData/gtfs/issues/605) questions keys with optional fields in other tables. Here both visit key fields are expressly required. [Issue 604](https://github.com/MobilityData/gtfs/issues/604) concerns generated runs, a reason to limit the claim to the table.
* [Issue 257](https://github.com/MobilityData/gtfs/issues/257) questioned new types of location. [PR 258](https://github.com/MobilityData/gtfs/pull/258) clarified the reference. [PR 236](https://github.com/MobilityData/gtfs/pull/236) addressed what the parent file can contain. These two questions must stay separate. [PR 171](https://github.com/MobilityData/gtfs/pull/171) did not establish persistent identity across datasets.
* [Issue 337](https://github.com/MobilityData/gtfs/issues/337) records debate about single-row travel within one zone. [Issue 338](https://github.com/MobilityData/gtfs/issues/338) considered another grouping approach. [PR 433](https://github.com/MobilityData/gtfs/pull/433) merged between the snapshots. B L318–321 controls here. None of the screened leads supplies a controlling contrary amendment to these scoped propositions. Further corrections remain possible.

## Reinspection and custody

No original files are included. Retrieve each raw URL from its source record as unchanged bytes. Confirm the whole-file SHA-256. For every dependency split at LF, counting from line 1. Include the terminator if present. Check each line's start and end offsets, then its SHA-256. The reinspection matched 80 cited intervals from 22 distinct lines in A and 113 intervals from 29 lines in B. This repeat check used the same research execution. Another execution must reopen both sources and independently challenge the meaning and applicability of every claim.

Both root LICENSE files name Apache 2.0. The overviews in gtfs/spec/en/README.md carry a page-specific CC BY 3.0 notice with exceptions. Preserve upstream credits and restrictions. No ruling on their application to reference.md is made here. See the [index notice](../NOTICE) for exclusions. No license on original index work grants rights to these source files.

An initial sandbox DNS failure affected the branch check. The old upstream name redirected, and a commit-based tree lookup failed the expected tree identity check. Repeating with the explicit tree object solved that check. A path filter missed the reference until the complete file lists were inspected. One tracker body needed UTF-8 output for reinspection. The first broad reference display was truncated. Targeted rereads covered the cited fields. Times use the research host clock. HTTP Date values may differ. No trusted time or issuer status is inferred.

The following reads establish provenance and scope the objections. Names A and B refer to the cuts above. Links to search results or mutable discussions record discovery only. Digests identify the observed responses. The primary reference receipts are in the research trace.

| Auxiliary read | Retrieved UTC | SHA-256 |
| --- | --- | --- |
| [redirect](https://api.github.com/repositories/39152525) | 2026-12-31T13:42:25Z | 20715480cac5db615390bfc30851c8061049f714b2d2232c8d80ae71b80bfecb |
| [owner](https://api.github.com/repos/MobilityData/gtfs) | 2026-12-31T13:42:25Z | 20715480cac5db615390bfc30851c8061049f714b2d2232c8d80ae71b80bfecb |
| [A-cut](https://api.github.com/repos/MobilityData/gtfs/commits?sha=master&per_page=1&until=2023-12-31T23:59:59Z) | 2026-12-31T13:42:25Z | fe2a9f72fbd6a9a252e7372f9353d2c936be46a77afe05bdbac80411094ca169 |
| [A-tree](https://api.github.com/repos/MobilityData/gtfs/git/trees/b350f992cefadd96050f2123c591a7a5452e8e36?recursive=1) | 2026-12-31T13:42:36Z | 9e0239219248bb1e0264ee027a80237ded4691928b85f7a0c740150a8c84fa9e |
| [B-cut](https://api.github.com/repos/MobilityData/gtfs/commits?sha=master&per_page=1&until=2026-12-31T13:41:36Z) | 2026-12-31T13:42:36Z | 0fc8b2476e91d34b04743b8e555bd8ff44ba63ea1e7b4eb5d6ac09dee9a2b579 |
| [B-tree](https://api.github.com/repos/MobilityData/gtfs/git/trees/8b0e6000493b8b96e855068e54f6af4780aaacf2?recursive=1) | 2026-12-31T13:42:37Z | 851fbbda401b65e0d1b3421590bb74b7aecdb13421d06090508bc91be54287b1 |
| [A-README.md](https://raw.githubusercontent.com/MobilityData/gtfs/b7763053cd00f581e402e2742995107d9820bac6/README.md) | 2026-12-31T13:43:39Z | 09395eb8353823a58327cdd05b298235cb52f671a9ce34b5aa5722c82bccbe89 |
| [A-LICENSE](https://raw.githubusercontent.com/MobilityData/gtfs/b7763053cd00f581e402e2742995107d9820bac6/LICENSE) | 2026-12-31T13:43:39Z | 9ebd66b7d7dd21f55cefe64ecabf21677ce47e8f0a40a2e8e310ac81ec669242 |
| [A-gtfs_README.md](https://raw.githubusercontent.com/MobilityData/gtfs/b7763053cd00f581e402e2742995107d9820bac6/gtfs/README.md) | 2026-12-31T13:43:39Z | f879a0e073f85f6549d61a607183ef46e3b7803e4fc10c4eef6df59295215a82 |
| [A-gtfs_spec_en_README.md](https://raw.githubusercontent.com/MobilityData/gtfs/b7763053cd00f581e402e2742995107d9820bac6/gtfs/spec/en/README.md) | 2026-12-31T13:43:39Z | d486a21fa7a6a37137b763a4641f83c7cbecaf8350ab64040ff677ed043f9632 |
| [A-gtfs_CHANGES.md](https://raw.githubusercontent.com/MobilityData/gtfs/b7763053cd00f581e402e2742995107d9820bac6/gtfs/CHANGES.md) | 2026-12-31T13:43:40Z | dcb28345abe2c4cb517f81f11bad386ebde7e342d3be51058db7a9e6d0496004 |
| [B-README.md](https://raw.githubusercontent.com/MobilityData/gtfs/68a4380eff479acf29f8feaa48eb002706f1868c/README.md) | 2026-12-31T13:43:40Z | 428408fa91cdf911d05f285e691e885a48badae3df68cb73ccf2510646961671 |
| [B-LICENSE](https://raw.githubusercontent.com/MobilityData/gtfs/68a4380eff479acf29f8feaa48eb002706f1868c/LICENSE) | 2026-12-31T13:43:40Z | 9ebd66b7d7dd21f55cefe64ecabf21677ce47e8f0a40a2e8e310ac81ec669242 |
| [B-gtfs_README.md](https://raw.githubusercontent.com/MobilityData/gtfs/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/README.md) | 2026-12-31T13:43:40Z | abf6cab6509ba9621855b815d8b2d54d1b5f126609090fe2349ab99ee990ab09 |
| [B-gtfs_spec_en_README.md](https://raw.githubusercontent.com/MobilityData/gtfs/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/spec/en/README.md) | 2026-12-31T13:43:40Z | aef869cfa80a860f007dfd9b23de114b3e89fe43dadc628f93a771a4ac009e92 |
| [B-gtfs_spec_en_revision-history.md](https://raw.githubusercontent.com/MobilityData/gtfs/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/spec/en/revision-history.md) | 2026-12-31T13:43:40Z | 3e159f6df5974c18735a692fbf6295666b643cdf9da3b00413f1712c0dabc201 |
| [B-gtfs_Governance_introduction.md](https://raw.githubusercontent.com/MobilityData/gtfs/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/Governance/introduction.md) | 2026-12-31T13:43:40Z | 606ba19eb65d4bcaecd18ca8e7d1ff6860c78d08e76134f3062c94a2c0c375d4 |
| [search-0](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gtfs%20%22stop_sequence%22%20in%3Atitle%20created%3A%3C%3D2026-12-31T13%3A41%3A36Z) | 2026-12-31T13:43:54Z | 8d689fd4d94be97a216a9b879674f606e9b54dfa0c6b8b5599faab066d6e8b34 |
| [search-1](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gtfs%20%22stop_id%22%20in%3Atitle%20created%3A%3C%3D2026-12-31T13%3A41%3A36Z) | 2026-12-31T13:43:54Z | 57fa99153bb5c0babe88232f63b7b6424f9d0e112ea366a7f7c2c7b635dfc96d |
| [search-2](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gtfs%20%22primary%20key%22%20in%3Atitle%2Cbody%20created%3A%3C%3D2026-12-31T13%3A41%3A36Z) | 2026-12-31T13:43:55Z | b71aa82322cda980a9cb93e2d283a131aa08340f3c03fb6dbec233da07fddbc8 |
| [search-3](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gtfs%20%22errata%22%20in%3Atitle%2Cbody%20created%3A%3C%3D2026-12-31T13%3A41%3A36Z) | 2026-12-31T13:43:55Z | c9938edecb99d754b2d039ac9eec320a94c769b6a6417921e2dcbef9e2fe01a0 |
| [search-4](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gtfs%20%22location_group_id%22%20in%3Atitle%20created%3A%3C%3D2026-12-31T13%3A41%3A36Z) | 2026-12-31T13:43:55Z | c9938edecb99d754b2d039ac9eec320a94c769b6a6417921e2dcbef9e2fe01a0 |
| [search-5](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gtfs%20%22same%20stop%22%20in%3Atitle%2Cbody%20created%3A%3C%3D2026-12-31T13%3A41%3A36Z) | 2026-12-31T13:43:56Z | 1989365ab47a2981592cec9bef8ad2855a86fd1061da7c1ba804c3e24e5628dd |
| [issue-605](https://api.github.com/repos/MobilityData/gtfs/issues/605) | 2026-12-31T13:44:11Z | 9572e22f0d51d81820a07c4e28ea25337594a4620c6258e81c8ecdb1aeddd110 |
| [issue-266](https://api.github.com/repos/MobilityData/gtfs/issues/266) | 2026-12-31T13:44:12Z | f035b9ac331613edeab12d96212bdaa401430ac2569dba31bda698b7c4d4c438 |
| [issue-258](https://api.github.com/repos/MobilityData/gtfs/issues/258) | 2026-12-31T13:44:12Z | a5ab185fbca886a72abedc85f61526db648a1e8f5139dfabf715a20f1a88d7e8 |
| [issue-278](https://api.github.com/repos/MobilityData/gtfs/issues/278) | 2026-12-31T13:44:12Z | 55af4043a1ca275c3214198f194d98c3d7bd556f66cd84b410a92976332bb064 |
| [issue-433](https://api.github.com/repos/MobilityData/gtfs/issues/433) | 2026-12-31T13:44:13Z | e0821ce8f21257e041bc6ef9632fe2851607b41034d0e879326f1903fa2ecbca |
| [issue-337](https://api.github.com/repos/MobilityData/gtfs/issues/337) | 2026-12-31T13:44:14Z | e76b4710239db154b04b763bea3e89a0dc79740cde299f45507d4eafe9a8ecc5 |
| [issue-604](https://api.github.com/repos/MobilityData/gtfs/issues/604) | 2026-12-31T13:44:14Z | 907850c945b8eb4eff53680332ae0829e634426f8a036c1f633c8724e5e9f707 |
| [issue-236](https://api.github.com/repos/MobilityData/gtfs/issues/236) | 2026-12-31T13:44:15Z | 4a3b163307ebd9a8331942a5813fed4dba5ccaa134845b17d4f2fe1b16181867 |
| [issue-171](https://api.github.com/repos/MobilityData/gtfs/issues/171) | 2026-12-31T13:44:15Z | 39885aa6de121c3d47931bd5a32cc7b15d82e3547c90f6b004f5e86b04b8ae1e |
| [issue-338](https://api.github.com/repos/MobilityData/gtfs/issues/338) | 2026-12-31T13:44:15Z | 8a5ec7be3f2523ce5b98a8ba934c41eacae574b7973fc028b57ee585b61a250f |
| [comments-605](https://api.github.com/repos/MobilityData/gtfs/issues/605/comments?per_page=100) | 2026-12-31T13:44:15Z | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| [comments-337](https://api.github.com/repos/MobilityData/gtfs/issues/337/comments?per_page=100) | 2026-12-31T13:44:16Z | 073eac39e8809b1fcc6db93f48d262f0ad05bc2279d57061cef34bc7f4ebf648 |
| [issue-review-257](https://api.github.com/repos/MobilityData/gtfs/issues/257) | 2026-12-31T13:44:32Z | c5fece5bd46998740c6040c3ac5b78a01860e1b5eec1d8afd4cdf7be8fb4ec26 |
