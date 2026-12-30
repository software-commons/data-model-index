# Data Model Index

Identify the meaning and constraints of information that must survive a change in representation.

The [adopted review process](ADOPTION.md) includes executable, synthetic examples for preserve-key, accept-addresses, preserve-presence, detect-name-reuse, preserve-interval, preserve-address-links. The charter below describes intended coverage. Scientific review, qualification and distribution remain open.

The count operation checks cardinality. For a concrete child identity check, use the separate two-address example. See [the new cases](fixtures/preserve-address-links/cases.json).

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
