# Data Model Index

Identify the meaning and constraints of information that must survive a change in representation.

The [adoption proposal](ADOPTION.md) includes executable, synthetic examples for preserve-key, accept-addresses, preserve-presence, detect-name-reuse, preserve-interval. The charter below describes intended coverage. Research, protected adoption, qualification and distribution remain open.

## Intended coverage

Entities, attributes, keys, cardinalities, relationships, invariants, null semantics and model revisions.

File encodings, programming syntax and database product behavior are outside scope.

## Illustrative questions

- Can an order have more than one delivery address?
- How does a missing field differ from an explicitly unknown value?

## Evidence and limitations

Formal model definitions, published logical schemas and constraint specifications should identify the governing edition. Sample rows alone cannot establish an invariant.

[Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md)
