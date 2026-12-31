# Independent review of GTFS visit identity

Both references support repeated service at one stop. A trip can visit A, then B, then A again. To preserve the visits, keep each trip and sequence pair and its link to the right stop. Replacing the sequence with the stop ID loses one distinction. Even a projection that keeps all the keys can swap two links.

I found support for the 16 proposed revision 1 claims in their stated scopes. This finding covers the 16 direct bindings in [DM-GTFS-VISIT-01](gtfs-visit-brief.md). All six subjects are local research candidates. Seven questions at each of two snapshots give 14 question and snapshot combinations. B splits the stop-field obligation into two claims and adds a cross-collection restriction. There is no completeness claim for GTFS, no disposition and no release or operation decision.

## Decision criteria and inputs

I required a governing statement in the selected English reference, the correct logical table and dataset, explicit conditions, and the exact modality. A mismatch in the pin, an unverifiable citation, an unresolved opposing rule or a stronger conclusion than the text warrants would block support. I checked definitions, field requirements, references and exceptions. I tried alternative keys, identity collisions, reversed references and transfers between editions. I used the SCES and SCIRS pins in the brief at index base `adcef83692a7fd7ba8afb8fd6d205dbfac668b4e`.

I started with only the brief and 34 proposed record files for this study. SHA-256 of the brief was `34583d9894b2130caeadd9aeca73e32e4b234127e1a903b6566c51aa2c015ec2`. To reproduce the blind manifest, map repository-relative paths for the 16 claims, 16 dependencies and two sources to lowercase SHA-256 of their file bytes. Encode as compact UTF-8 JSON with sorted keys and a final LF. The digest was `dc5b17c96090a686510c78844d34530e4a9291850f7735ab7381fc04de7c76dc`.

The [earlier English text, A](https://github.com/MobilityData/gtfs/blob/b7763053cd00f581e402e2742995107d9820bac6/gtfs/spec/en/reference.md) and [later English text, B](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/spec/en/reference.md) have a single community lineage. The old GitHub API name redirected to repository 39152525, matching [MobilityData/gtfs](https://api.github.com/repos/MobilityData/gtfs). At each cutoff, the first result of the default branch commits query with `until` and `per_page=1` matched the supplied commit. I used the returned tree SHA to retrieve the complete recursive tree. For each raw document, SHA-1 of the Git blob header and contents matched the entry for `gtfs/spec/en/reference.md`.

[A’s amendment process](https://github.com/MobilityData/gtfs/blob/b7763053cd00f581e402e2742995107d9820bac6/gtfs/CHANGES.md#L1-L5) identifies the English authority. [B’s directory](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/README.md#L1-L6) distinguishes the reference from practice guidance. I checked the [governance transition](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/Governance/introduction.md#L1-L5) and [change process](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/Governance/change-process.md#L1-L7). The [August entry](https://github.com/MobilityData/gtfs/blob/68a4380eff479acf29f8feaa48eb002706f1868c/gtfs/spec/en/revision-history.md#L1-L7) postdates B’s April heading and concerns transfers. The exact commit controls. Neither the heading nor the search cutoff establishes an effective date.

## What the fields establish

The table uses suffixes after `gtfs-b7763053cd-` for A and `gtfs-68a4380eff-` for B. Line numbers refer to raw bytes with LF boundaries. The introductory definitions at A 48–49, 62–64, 76 and 98 and B 59–60, 75–78, 89 and 113 supply dataset, record, presence, ID and key meanings.

| Claim suffix | A lines | B lines | Independent reading |
| --- | --- | --- | --- |
| visit-key | 273, 277, 281 | 311, 315, 321 | Both key components are required. A different stop cannot cure a repeated pair. The separate translation fields at A 706–707 and B 935–936 are consistent with this reading. |
| repeat-stop | 280–281 | 318, 321 | Both texts expressly allow repeated service of a stop on one trip. The sequence must still increase. |
| stop-required | 62, 280 | 75–78, 318 | Every A row needs the reference. B requires it when neither alternative is defined. |
| stop-forbidden | Outside this comparison | 318–320 | Either alternative prohibits a stop reference, even to an otherwise eligible platform. |
| stop-target | 194, 203, 280 | 220, 229, 318 | An existing stop or platform with type zero or empty meets the type test. A parent station, entrance, node or boarding area fails it. |
| trip-target | 243, 277 | 271, 315 | The required reference goes from the visit to a trip in that dataset. A route alone cannot supply it. |
| trip-key | 237, 241–243 | 265, 269–271 | Varying route and service does not permit duplicate trip IDs. |
| stop-key | 109, 190, 194 | 124, 216, 220 | Uniqueness covers all rows of a supplied table, including different types. B’s conditional file presence does not remove a row obligation. |
| stop-namespace | Unassessed | 220, 792, 805–806, 819, 827 | The stop ID cannot also define a group or zone. The group membership rows reuse references. They do not define new stops. |

## Replaying the challenges

The [logical cases](../sces/artifacts/gtfs-visit-review/logical-cases-1.json) use invented scalar symbols, with exact equality stipulated. Repeat the common tests separately for A and B. These are counterexamples to stronger inferences. They are not observations of a feed.

1. Read each visit as trip `t`, sequence `n`, stop `s`. For each string under `distinct`, project onto those columns in that order and count distinct tuples. The six visits give 6 for `tn` and `nt`, 2 for `t`, 3 for `n`, 4 for `s` and 5 for `ts`. Reversing input storage order leaves those counts unchanged. Duplicating the table in a second dataset gives 12 scoped keys and 6 after dropping the dataset.
2. Replace the final row with T, 9, C. All six triples remain distinct but only five pairs survive. Along a stipulated trip, 2, 5, 9 increases, 5, 2, 9 remains unique but decreases once, and 2, 5, 5 fails both tests.
3. Exchange B and D at sequence 5 between T and U. Compare the two maps from `tn` to `s`. Two links change despite unchanged keys, trip counts and stop frequencies.
4. For trip rows and stop rows, count the distinct first fields. Two triples with one trip ID fail even with different routes and services. Two locations sharing A fail even with different types. Compare child and parent ID sets in both directions. T,U against T,V lacks U. Against T,U,V the child references resolve and the reverse difference still contains V. This test leaves other service duties ungraded.
5. For B, enumerate three bits for a defined stop, group and zone, respectively. Without either alternative, only 100 meets the stop condition. With an alternative, 001, 010 and 011 meet the stop condition. The other two clauses reject 011. Thus only 100, 010 and 001 survive all three presence checks. B 321 and 323–324 impose further constraints. The general trip description at line 126 cannot turn a prohibited reference into a required one. No complete trip feasibility follows.
6. Test a stop ID against each other collection by equality. In the fourth collision case, only the group and zone coincide. The recorded false result means the stop is uninvolved. This narrow check cannot authorize that pair.

An A platform reference retained alone can meet B’s field requirement. Replacing its target with the parent station fails the type test. Transferring a B group-only or zone-only row back to A without adding a stop fails A’s presence requirement. Nothing here selects a replacement stop, defines collation, resolves a cross-version identity or guarantees migration. Empty type, absent stop, literal null, missing observation and unknown definedness must remain separate. I assigned no bit to an unknown and inferred no physical handling of blanks.

## Contrary evidence and reconciliation

I screened public issue and pull request titles with creation through the brief cutoff. Separate quoted searches for stop_sequence, stop_id, trip_id, location_group_id, primary key, flex, stop_times and location_type returned 2, 5, 3, 0, 5, 11, 2 and 3 results. A body search for both stop_id and location_id returned one. I used a limit of 100 per query and examined relevant descriptions. Results may overlap and later edits remain possible.

* [Issue 605](https://github.com/MobilityData/gtfs/issues/605) raises optional key components elsewhere. The declarations here independently require each component. [Issue 227](https://github.com/MobilityData/gtfs/issues/227) concerns frequency service. A 572 and B 662 specify a separate key in that table.
* [Issue 257](https://github.com/MobilityData/gtfs/issues/257) tests whether the expanded parent types in [change 236](https://github.com/MobilityData/gtfs/pull/236) imply additional valid targets. The field restriction in both pins reflects [clarification 258](https://github.com/MobilityData/gtfs/pull/258).
* [Change 433](https://github.com/MobilityData/gtfs/pull/433) merged between these cuts. [Issue 452](https://github.com/MobilityData/gtfs/issues/452) addresses omission of a whole file. [Issue 338](https://github.com/MobilityData/gtfs/issues/338) debates another model. [Issue 590](https://github.com/MobilityData/gtfs/issues/590) concerns the French documentation. I found no contrary governing rule for these exact scopes.

I froze the independent judgments before opening the [author’s findings](gtfs-visit-findings.md). Both runs used GPT-6. The later execution had fresh context, distinct source reads and separate judgments. Agreement supplies no extra authority. All 16 conclusions agreed. In a subsequent check I repeated the author’s six searches in their recorded order. All six response hashes matched. The 2, 5, 24, 0, 0 and 38 results gave 65 distinct repository numbers. The author’s three-stop example reproduced three trip and sequence pairs, two trip and stop pairs and two changed destinations.

I followed [issue 266](https://github.com/MobilityData/gtfs/issues/266) and [change 278](https://github.com/MobilityData/gtfs/pull/278) on an alternative composite trip key. Both pins expressly name the single field. [Issue 337](https://github.com/MobilityData/gtfs/issues/337) discusses one-row zone travel, which differs from repeated service at a stop. [Issue 604](https://github.com/MobilityData/gtfs/issues/604) concerns generated runs. [Proposal 171](https://github.com/MobilityData/gtfs/pull/171) cannot supply a guarantee across datasets. This search cannot exclude undiscovered corrections.

## Custody and replay

The review execution was `01a2cc5f-27ce-71e0-ace1-51c17200a247`. Formal review ran from 13:53:13 to 13:58:54 UTC on 2026-12-31. The web reader could not open A and the first local request failed DNS resolution at 13:54:09. Anonymous HTTPS succeeded at 13:54:18 for A and 13:54:24 for B. The [inspection receipts](../sces/artifacts/gtfs-visit-review/independent-1.jsonl) record another direct read of each at 13:57:05 and 13:57:06 with the actual tool invocation and commit. Server request identifiers repeated across reads, so they cannot identify a distinct execution. Times use the review host clock.

For each source, check raw SHA-256, split bytes with terminators retained, sum prefix lengths to locate each cited line and hash its half-open slice. I repeated the calculation from LF offsets. The [citation results](../sces/artifacts/gtfs-visit-review/citations-1.json) record 80 matches over 22 distinct lines in A and 113 over 29 in B. Repeated lines count once per binding in those totals. Logical cases ran at 13:57:37 under `exec-5cd1b557-bf5e-487c-9102-1bfb51384f36`. The subsequent search and example check ran at 14:00:08–14:00:15 under `exec-126a2d65-c68a-4086-a368-3115e1eaa251`.

This review credits the GTFS community. I checked both root licenses and the distinct notices in the English overview pages. No upstream files are included and no reuse determination is made. Review these historical pins annually and reopen earlier under the triggers in the brief. This assessment does not authenticate the original research invocation, approve a technical change or qualify a release.
