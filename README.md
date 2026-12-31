# Data Model Index

Identify the meaning and constraints of information that must survive a change in representation.

The [adopted review process](ADOPTION.md) includes executable, synthetic examples for preserve-key, accept-addresses, preserve-presence, detect-name-reuse, preserve-interval, preserve-address-links. The charter below describes intended coverage. Scientific review, qualification and distribution remain open.

The count operation checks cardinality. For a concrete child identity check, use the separate two-address example. See [the new cases](fixtures/preserve-address-links/cases.json).

## Try a projection

With the [pinned Commons Engine 1.1.1](ADOPTION.md) installed or on `PYTHONPATH`, run `python -B examples/projection.py` from this checkout. The [example](examples/projection.py) returns fourteen synthetic requests, the original choices and the complete answers. It takes no arguments. The results include the evidence, status and any gaps.

* **Key columns** — Compare two tenants with the same local identifier. Keeping only `local` loses the distinction. Keeping `local` and `tenant` in either order preserves it. The `pair` entry shows the two original rows and the projected values in the requested order. One distinct pair cannot prove uniqueness for all rows. This example copies values exactly. Renaming, replacing a value with a constant and assuming a different key are outside this test.
* **Missing values** — A nonempty string is an exact symbolic code. Python `None` means the target has no code for that state. The `omission` and `unknown` flags report availability. The `distinct` flag requires both codes and compares them. Set the `null` flag only for a separate null code that differs from both other codes.
* **Disputed null** — In the supported example only omission and explicit unknown are legal. The second record disputes whether null is legal too. When the two known states have distinct codes, sharing the omission code with null leaves that second answer undecided. Giving null its own code resolves the Boolean result while the conflict status and gap remain. Always inspect both.

Compare `known_states` with `if_null_allowed` for each set of codes. These two decoding exercises show each missing code and the states sharing a code. The second assumes that null is legal alongside omission and explicit unknown. This is a hypothetical alternative in both records. Neither exercise changes the evidence or resolves a dispute.

These conventions apply to these two 0.1.0 fixtures. They make no assumption about how a file format treats a blank or how a real system compares values.

## Can a round trip hide a field swap?

Run `python -B -m examples.invoice` with the same reader. The
[invoice comparison](examples/invoice.md) shows where each value lands after a
rename. Test both directions and inspect disputed or missing field IDs
separately from a successful return trip.

## Can equal counts hide a change of owner?

Run `python -B -m examples.addresses` with the same reader. The
[address comparison](examples/addresses.md) follows two orders with the same
local number into a flat table. Each keeps one ship and one bill link, yet
the two billing values cross tenants. Compare both directions and try a
duplicate link, an omitted relation or an unknown value.

## Review the station research

The [study brief](research/gbfs-station-identity-brief.md) and [findings](research/gbfs-station-identity-findings.md) cover four proposed identity records across two GBFS editions. The study distinguishes uniqueness among stations from a requirement to represent a station in another collection. It supplies no literal join algorithm. The records remain outside any release selection. See the [independent assessment](research/gbfs-identity-independent-review.md) for counterexamples and a distinction between edition dates and later edits.

For an offline citation check, use two authorized local copies of `gbfs.md`, one from [v2.3](https://raw.githubusercontent.com/MobilityData/gbfs/4f0cc7024ff5ba71d3c3e861c3ff23a281ef71f8/gbfs.md) and one from [v3.0](https://raw.githubusercontent.com/MobilityData/gbfs/457cb71121348ad6c07384b7743ea7df994a4ebb/gbfs.md). Preserve the original bytes, including line endings. Keep the files outside the index checkout. From the trusted checkout, substitute both paths in edition order.

```sh
python -I -B tools/check_station_citations.py ../v2.3/gbfs.md ../v3.0/gbfs.md
```

The command checks both document hashes and five line and byte ranges per claim. It counts repeated passages separately for each citation. Expect 20 matches in total. A changed input, misplaced line boundary or changed excerpt digest stops the check. No source text is included or downloaded. A match establishes byte agreement only. Reviewers must still assess source authority, scope, meaning and contrary evidence.

## Can one trip visit the same stop twice?

Suppose a trip visits A, B and A again. Replacing each visit's sequence
with its stop ID collapses two visits. Even with every visit key intact,
two trips can exchange destinations while the stop counts stay equal.
The [study](research/gtfs-visit-findings.md) and
[independent review](research/gtfs-visit-independent-review.md) compare
two GTFS Schedule snapshots. The [six leads](registry/coverage/current.json)
remain provisional. The author’s findings predate the separate review.

Run `python -B -m unittest discover -s tests -p test_visit_study.py` from
this checkout. The [offline checks](tests/test_visit_study.py) compare
the retained citation links, replay the swap and exercise all eight
combinations of three location fields. Passing the stop field check
alone can still leave two alternatives active. These checks use
retained research examples and cannot validate a feed.

## Intended coverage

Entities, attributes, keys, cardinalities, relationships, invariants, null semantics and model revisions.

File encodings, programming syntax and database product behavior are outside scope.

## Illustrative questions

- Can an order have more than one delivery address?
- How does a missing field differ from an explicitly unknown value?

## Evidence and limitations

Formal model definitions, published logical schemas and constraint specifications should identify the governing edition. Sample rows alone cannot establish an invariant.

[Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md)

## License and attribution

For authorized original contributions, [Apache-2.0](LICENSE) covers code and tests. [CC BY 4.0](LICENSE-DATA) covers data and documentation. Credit Software Commons Data Model Index contributors and retain individual credits. See [NOTICE](NOTICE) for attribution, exclusions and upstream terms. Existing grants and specific notices remain in effect.
