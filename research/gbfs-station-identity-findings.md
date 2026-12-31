# GBFS station identity discovery log

DM-GBFS-IDENTITY-01 · Research only · [Frozen brief](gbfs-station-identity-brief.md) · Cutoff 2026-12-31T00:38:49Z

Four proposed claims describe two obligations in each of two assigned editions. Each claim uses a single governing source. The same project produced both editions. No lead has been admitted as a canonical identity, selected for publication or mapped to D1 through D9.

## Disposition of the leads

The brief assigns four opaque subject IDs. Each denotes the station represented in the indicated file of one edition. The entity scope names the collection. The statement and value specify the property. Each row identifies a proposed claim at revision 1.

| Edition | Collection | Candidate | Reason for retaining it |
| --- | --- | --- | --- |
| 2.3 | station_information | gbfs-2-3-station-id-unique | ID rule at L189–193 applies to the station field at L561–568. |
| 2.3 | station_status | gbfs-2-3-status-station-counterpart | The obligation runs from a status station to its information entry at L679–686. |
| 3.0 | station_information | gbfs-3-0-station-id-unique | ID rule at L203–208 applies to the station field at L703–710. |
| 3.0 | station_status | gbfs-3-0-status-station-counterpart | The obligation runs from a status station to its information entry at L845–852. |

The discovery set comprises only these two editions and two station collections per edition. All four subjects were examined. The field definition supplies context for each uniqueness claim. The stronger proposal to require a particular literal join remains unestablished in both editions. Implementations, other editions and population coverage remain unassessed.

## Controlling texts and limits

The [v2.3 specification](https://raw.githubusercontent.com/MobilityData/gbfs/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/gbfs.md) and [v3.0 specification](https://raw.githubusercontent.com/MobilityData/gbfs/457cb71121348ad6c07384b7743ea7df994a4ebb/gbfs.md) give their own edition at L8 and L7 respectively. The pinned READMEs identify the project and release dates (2.3 L29–34 and L83–84, 3.0 L31, L49, L70 and L82). The older text links to NABSA/gbfs. The MobilityData/gbfs project lists both versions. Both tag targets matched the assigned commits, and each unmodified file matched the object named by its commit tree. The v2.3 project date is April 5, 2022. Its [release entry](https://github.com/MobilityData/gbfs/releases/tag/v2.3) was posted on April 28 and records an April 29 update. The [v3.0 release](https://github.com/MobilityData/gbfs/releases/tag/v3.0) gives April 11, 2024. The source records use the project dates. The exact commits control.

The field tables use ID for station_id. The general rule makes uniqueness mandatory among distinct stations. Both editions explicitly distinguish the global system_id scope (L336 and L408). We bound comparisons to one dataset and one edition. We did not infer an outermost uniqueness boundary. Two different stations sharing a station_id within one station information collection fail that condition. The same characters in two datasets or in a different type of identifier cannot establish a collision within the scoped collection. A repeated reference to one station is a different case from two station identities. The optional short_name (L570 and L712), alternative deep link identifiers (L1374 and L1686) and changes to permissible ID characters in v3.0 do not displace this test.

The station files are conditionally required for systems using docks (2.3 L56–58, L68–69 and 3.0 L57–59, L70–71). Each claim uses required modality within its explicit population. File omission in a system without docks supplies no represented station to test. There is no inference from missing data to a negative finding. An omitted value, null, an unknown station and a conflicting identifier are separate cases outside the two tests. No equality of those states is assumed.

The status text requires a corresponding information entry for each represented station. Status for A and information only for a different B fails this test. Reversing that direction requires a separate reading of L563 or L705. The field descriptions point to station information, while the vehicle rows (L798 and L964) use more explicit reference language. The examples show different identifiers in separately labeled information and status examples (2.3 L603, L631, L712, L743 and 3.0 L750, L786, L878, L909). No statement binds them into one paired dataset. They establish neither an exemption nor an equality operation. Mapping reversals, splitting a composite key and preserving multiplicities through migration require additional premises and remain untested.

## Corrections and counterevidence

I checked the project tags and release notes, then inspected the relevant ID, station information and station status passages in the later 3.1 release (L214, L715–720, L857–862) and 3.2 release candidate (L214, L802–807, L946–951) for possible corrections. These are separate editions. I found no change in those passages that displaces either historical obligation. The 3.0 changes to ID characters and capacity fields do not replace the uniqueness or counterpart clauses. I excluded draft and later editions from support.

The issue search used the project repository and the brief cutoff on creation dates. Searches for errata in titles and bodies, correction in titles, station_id in titles and bodies, station in titles, and unique in titles and bodies returned 0, 7, 11, 41 and 13 results respectively, covering 69 distinct issue or pull request numbers. I screened titles and relevant wording and opened the potentially material reports and the four comment threads below. The searches are bounded. Later edits, material outside these queries and records outside public access may be missed.

* [#535](https://github.com/MobilityData/gbfs/issues/535) reports duplicate stations on a 1.1 feed. The discussion treats this as a feed issue. It cannot establish a permitted exception in either pinned edition.
* [#869](https://github.com/MobilityData/gbfs/issues/869#issuecomment-4482601471) describes using the same station ID to match entries. That advice gives no edition-specific rule for a comparison algorithm.
* [#31](https://github.com/MobilityData/gbfs/issues/31) and [#115](https://github.com/MobilityData/gbfs/issues/115) discuss identifier types in earlier texts. They do not supply a later controlling correction.
* [#392](https://github.com/MobilityData/gbfs/issues/392) concerns dependent capacity fields. [#721](https://github.com/MobilityData/gbfs/pull/721) concerns coordinates at virtual stations. Neither changes these predicates.

No applicable contradictory requirement surfaced in this search. A material correction, dispute or mismatch triggers a new check before reuse. Annual revalidation reflects the stability of historical pins while allowing for newly identified corrections and provenance changes.

## Reinspection

The initial sandbox DNS lookup failed for both raw documents. The successful public HTTPS reads are bound to the research records. Two attempted root LICENSE reads returned HTTP 404. The applicable page notices are in gbfs.md itself (2.3 L1453–1459 and 3.0 L1780–1786). GBFS community materials retain [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) where indicated and all applicable separate terms. The project [NOTICE](../NOTICE) covers authorized original index material. No source files are included.

Read each source at its exact HTTPS locator as bytes. Check captured_sha256, then hash every interval in the dependency locator without normalizing newlines. The structured citation offsets require an in-registry artifact under SCES-1.0, so the locators carry the exact intervals and hashes. The safe receipt excerpt contains one successful acquisition per document, reused for both bindings to that document. Private logs retain failures and response metadata. Timestamps use the research host’s UTC clock. A separate reviewer must reacquire both texts.

The following auxiliary reads supported authority checks and the search for objections. Their response digests identify the retrievals. Mutable API responses may change. The exact gbfs.md source revisions alone support the claims.

| Auxiliary read | Retrieved UTC | Response SHA-256 |
| --- | --- | --- |
| [2.3-README.md](https://raw.githubusercontent.com/MobilityData/gbfs/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/README.md) | 2026-12-31T00:40:05Z | a1cc4ae1795277d5b50095d66ce288a03c2f1a69fba9ddd81bf6afe725a67aae |
| [3.0-README.md](https://raw.githubusercontent.com/MobilityData/gbfs/457cb71121348ad6c07384b7743ea7df994a4ebb/README.md) | 2026-12-31T00:40:05Z | f53a6e18c8026c36809fe3ca1d93e374a9f5dc28e02d6bc8082c4a64411fef70 |
| [tags.json](https://api.github.com/repos/MobilityData/gbfs/tags?per_page=100) | 2026-12-31T00:40:05Z | dd1c981435349c7bca83b9bf6bb3eb840362aad7d5abc3e25ce4c1845ef07889 |
| [releases.json](https://api.github.com/repos/MobilityData/gbfs/releases?per_page=100) | 2026-12-31T00:40:05Z | 3328bf19f8b45f6ab6a3b9f65a2ad4077eba3ef2b74bdbc78e6b3ad8c2dc0e74 |
| [2.3-tree.json](https://api.github.com/repos/MobilityData/gbfs/git/trees/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8) | 2026-12-31T00:40:05Z | c1b4922efc4e0f95c4d1b130e3b2a7655bdc3b812f32abe6bcb7680f550e9870 |
| [3.0-tree.json](https://api.github.com/repos/MobilityData/gbfs/git/trees/457cb71121348ad6c07384b7743ea7df994a4ebb) | 2026-12-31T00:40:06Z | 874f42678459c4223f5e864dcd9c666178977e8964d8e27a84de438cf24267e9 |
| [3.1-check.md](https://raw.githubusercontent.com/MobilityData/gbfs/06dddf8d087df8f9c419953c2dc7ce73100e44d8/gbfs.md) | 2026-12-31T00:40:45Z | 29def6b26eb0e8519b7bcdb8c8674d59c1e7f414ddbb5b787805555eb8ff103c |
| [3.2-RC-check.md](https://raw.githubusercontent.com/MobilityData/gbfs/328bacf31d2ea177d9a0dfe55467f55540ac8fab/gbfs.md) | 2026-12-31T00:40:45Z | b79cb4812857d669538bad084aedf8891d8e202be3f3d0cd50ca7b558751abb9 |
| [corrigenda.json](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gbfs%20errata%20in%3Atitle%2Cbody%20created%3A%3C%3D2026-12-31T00%3A38%3A49Z) | 2026-12-31T00:40:43Z | c9938edecb99d754b2d039ac9eec320a94c769b6a6417921e2dcbef9e2fe01a0 |
| [corrections.json](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gbfs%20correction%20in%3Atitle%20created%3A%3C%3D2026-12-31T00%3A38%3A49Z) | 2026-12-31T00:40:43Z | 0087c95e0589ee426bc2296c26f42e6567d0924260a71e3dd5072de40686246b |
| [station-id.json](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gbfs%20%22station_id%22%20in%3Atitle%2Cbody%20created%3A%3C%3D2026-12-31T00%3A38%3A49Z) | 2026-12-31T00:40:43Z | 50aa4bdea2f0cfe6795349179119d6dd77c54576625bdb4690900519552d1e08 |
| [stations.json](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gbfs%20station%20in%3Atitle%20created%3A%3C%3D2026-12-31T00%3A38%3A49Z) | 2026-12-31T00:40:44Z | a3dca7b41b5bf9fff939170f2b4f16d41b6758e47b84f197d5e32512bc1477ed |
| [uniqueness.json](https://api.github.com/search/issues?per_page=100&q=repo%3AMobilityData/gbfs%20unique%20in%3Atitle%2Cbody%20created%3A%3C%3D2026-12-31T00%3A38%3A49Z) | 2026-12-31T00:40:44Z | 0e75d634f54dbf6239543bfad2cf892e25f406e78a34e7ff929cc4deab3e7d1a |
| [issue-31.json](https://api.github.com/repos/MobilityData/gbfs/issues/31/comments?per_page=100) | 2026-12-31T00:41:30Z | 017e6cce77412d0c284f7b5afc8cf8f433f2e1394405fc398a40389865ea3e1a |
| [issue-115.json](https://api.github.com/repos/MobilityData/gbfs/issues/115/comments?per_page=100) | 2026-12-31T00:41:30Z | 05120c5c21debab1ee815519dad6e3dc847f06afda68d1408ded4b90010ef46d |
| [issue-535.json](https://api.github.com/repos/MobilityData/gbfs/issues/535/comments?per_page=100) | 2026-12-31T00:41:29Z | 49c3510065118a1e5bdc352355daa894db174ffb1e6d077f367afac166a276cf |
| [issue-869.json](https://api.github.com/repos/MobilityData/gbfs/issues/869/comments?per_page=100) | 2026-12-31T00:41:30Z | 8c4052f93514ae7783bad8da9199ec738b1cb3ab5bebe3f827de67c2615feb51 |
