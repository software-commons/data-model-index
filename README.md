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
