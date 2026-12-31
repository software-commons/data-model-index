# Independent finding on four GBFS station identity claims

I found support for all four revision 1 propositions in their stated scope. Each concerns stations represented in one dataset at one exact edition. An orphan status entry breaches the correspondence requirement. Two distinct stations sharing an identifier in station information breach the uniqueness requirement. These conclusions do not establish how to compare raw strings or determine station identity in practice.

The review used only the candidate claims, bindings and sources identified in the [brief](gbfs-identity-independent-brief.md). The four verification records bind the claim bytes. No author assessment was supplied. The Codex model family may be shared with the author. Independence here means a later execution with fresh context, direct inspection and separate judgments. The two revisions have one upstream lineage. I used no independent corroboration claim.

## What controlled each decision

| Claim revision 1 | Controlling passages in gbfs.md | Assessment |
| --- | --- | --- |
| gbfs-2-3-station-id-unique | [v2.3 ID rule](https://github.com/MobilityData/gbfs/blob/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/gbfs.md#L189-L193) and [station table](https://github.com/MobilityData/gbfs/blob/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/gbfs.md#L561-L568) | The table designates the station identifier as an ID. The type rule requires uniqueness and expressly uses stations to illustrate the relevant class. A vehicle privacy exception concerns persistence. |
| gbfs-2-3-status-station-counterpart | [v2.3 status](https://github.com/MobilityData/gbfs/blob/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/gbfs.md#L679-L686) and [information](https://github.com/MobilityData/gbfs/blob/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/gbfs.md#L561-L568) | Line 681 directly imposes the requested direction. The reference in the status table identifies the corresponding feed. The converse in line 563 alone would be insufficient. |
| gbfs-3-0-station-id-unique | [v3.0 ID rule](https://github.com/MobilityData/gbfs/blob/457cb71121348ad6c07384b7743ea7df994a4ebb/gbfs.md#L203-L208) and [station table](https://github.com/MobilityData/gbfs/blob/457cb71121348ad6c07384b7743ea7df994a4ebb/gbfs.md#L703-L710) | The nested field has type ID. The mandatory uniqueness clause is distinct from both the new character constraints and the preferred alphabet. The latter cannot weaken uniqueness. |
| gbfs-3-0-status-station-counterpart | [v3.0 status](https://github.com/MobilityData/gbfs/blob/457cb71121348ad6c07384b7743ea7df994a4ebb/gbfs.md#L845-L852) and [information](https://github.com/MobilityData/gbfs/blob/457cb71121348ad6c07384b7743ea7df994a4ebb/gbfs.md#L703-L710) | Line 847 requires the same station to appear in information. A different station, even one with similar attributes, cannot satisfy this duty. Line 705 addresses the reverse direction separately. |

Both editions define the effect of capitalized requirements at line 13. In v2.3 lines 56–58 and 68–69, and v3.0 lines 57–59 and 70–71, file publication depends on docks. Outside that trigger an optional feed can be omitted. Once a station is represented the specific station clauses apply. An empty status array has no station to trigger the proposed direction. A missing response leaves the contents unknown. The optional-file 404 provisions at lines 107 and 122 govern HTTP responses and supply no explicit exception for an orphan represented station. Advice about private stations, temporary shutdowns or latency does not cancel a stated requirement.

I treated the file names as logical feed names within one set of published feeds, consistent with v2.3 lines 248–257 and v3.0 lines 283–291. Literal endpoint suffixes may differ. The v3.0 manifest in line 66 can refer to multiple datasets. It supplies no basis for matching a station in another dataset. Neither the existence of multiple language distributions nor a timing difference between observations authorizes combining them to prove the claim.

## Search for contrary evidence

Discovery closed at 2026-12-31T00:49:04Z. I checked the [official documentation](https://gbfs.org/documentation/), [tags](https://api.github.com/repos/MobilityData/gbfs/tags?per_page=100), [releases](https://api.github.com/repos/MobilityData/gbfs/releases?per_page=100), release commits and their version tables. The tags resolved to the two proposed commits. The [v2.3 README, line 34](https://github.com/MobilityData/gbfs/blob/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/README.md#L34) points to the NABSA location and dates the edition to April 5, 2022. The [v3.0 README, lines 4, 49 and 70](https://github.com/MobilityData/gbfs/blob/457cb71121348ad6c07384b7743ea7df994a4ebb/README.md#L4-L70) identifies the MobilityData host, repeats the earlier edition date and dates v3.0 to April 11, 2024.

I interpreted the source field published as the edition date. The [v2.3 release notes](https://github.com/MobilityData/gbfs/releases/tag/v2.3) give April 5 for release and April 29 for update. GitHub reports April 28 UTC for its release event and the [tagged commit](https://github.com/MobilityData/gbfs/commit/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8), whose change quotes a numeric example in a vehicle record. These dates do not prove the pinned bytes were available on April 5. The [v3.0 notes](https://github.com/MobilityData/gbfs/releases/tag/v3.0) and [commit](https://github.com/MobilityData/gbfs/commit/457cb71121348ad6c07384b7743ea7df994a4ebb) identify the final edition. Later [label changes](https://github.com/MobilityData/gbfs/commit/41224085d1cae0c0dcc5cef74990efadddb01df6) do not change these obligations. As a check for a reversal, I inspected [v3.1](https://github.com/MobilityData/gbfs/blob/06dddf8d087df8f9c419953c2dc7ce73100e44d8/gbfs.md) lines 214, 715 and 857. The same three requirements appear there. I did not import that edition or any release candidate into the conclusions.

I searched MobilityData/gbfs commits for station_id, station_information, station_status, v2.3 and v3.0. I searched issues for station_id with unique or duplicate, station_information.json with corresponding, station_status with required, and each version with errata. Searches used up to 50 results per query. I followed the most relevant issue discussions.

* [Issue 31](https://github.com/MobilityData/gbfs/issues/31) raises representation and length. No rule for comparing or converting values follows from this review.
* [Issue 535](https://github.com/MobilityData/gbfs/issues/535) reports duplicates at a v1.1 endpoint. Its discussion treats the incident as a quality defect. A repeated record of the same station is also different from two distinct stations sharing an ID.
* [Issue 223](https://github.com/MobilityData/gbfs/issues/223) reports omitted information for temporarily unavailable stations. This challenges assumptions about feed behavior. The authors of the two pinned specifications make the requirement explicit.
* [Issue 822](https://github.com/MobilityData/gbfs/issues/822) discusses optional files, including empty arrays in dockless systems. A proposal to change distribution behavior does not amend either pinned specification.

No applicable contrary governing instruction, correction or withdrawal emerged from these checks. Search indexes and release listings can miss material. This is a scoped assessment with annual review for stable historical text and immediate reopening on any trigger in the brief.

## Boundary tests

I checked twelve logical examples per edition. The 24 checks gave the expected results. These examples challenge the interpretation with stipulated station identities. They are neither deployment observations nor a validation algorithm. Each edition was checked separately.

| Test | Result and limit |
| --- | --- |
| Distinct A and B, IDs 7 and 8 | The pair satisfies uniqueness. |
| Distinct A and B, both 7 | The pair fails uniqueness. |
| A repeated twice with ID 7 | No pair of distinct stations exists. The pair test alone cannot validate the row count. |
| East and West systems each have local ID 7 | Two scoped keys become one after dropping the system. The claim cannot justify that projection. |
| Status A and B, information A | Coverage fails in the proposed direction. Reversing the sets makes that test pass. |
| Status B, information A | Matching counts cannot rescue the missing station. |
| Status B and A, information A and B | Order does not change presence. |
| Status A twice, information A | Presence holds while two status occurrences remain. This test leaves multiplicity ungraded. |
| Both arrays empty | No represented status station triggers the rule. This says nothing about file obligations. |
| Status A, empty information | Missing counterpart. |
| Absent field, explicit null, unobserved value | Three separate local states. None establishes a known station comparison. |
| Identity seen only in another edition | Do not transfer that evidence into the tested edition. |

The examples use pairwise comparison of stipulated distinct stations and inclusion of the status station set in the information station set. All outcomes concern these tests alone. No candidate specifies an experiment or calculation to reproduce. The original text supplies each obligation.

## Custody and limits

The first raw HTTPS request failed at name resolution at 2026-12-31T00:47:11Z. The successful read at 00:47:20Z returned 104,671 bytes for v2.3 and 119,222 bytes for v3.0. For each of the four edges I split raw bytes at line boundaries retaining terminators, summed prefix lengths, compared the selected bytes with the cited half-open slice and recomputed SHA-256. All 20 span checks and both full-file hashes matched. The two inspection receipts each serve two bindings. Follow the trace capture prefix to the tool event within the execution in the brief. The suffix identifies the commit read by that event.

I also checked the notices at v2.3 lines 1453–1459 and v3.0 lines 1780–1786. The source records reflect the stated [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) notice with exceptions and marks reserved. This assessment credits the GBFS community and summarizes the specifications in original words. The sources remain external. No additional grant is implied. This review supplies no authorization for a release, operation, or external use.
