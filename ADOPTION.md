# Data Model Index review proposal

The [charter](README.md) defines the scope. This first adoption has no predecessor selection.
Require protection of main, observed SCES validation and Domain fixtures jobs and authenticated
review of gate changes before substantive research. Terms for original material remain open.
This proposal establishes no external facts or product qualification.

## Scientific review

Logical schemas, constraint definitions and migrations with their governing editions are the starting points. Check exact editions and corrections.
Scope predicates to the dimensions in [the manifest](sces/adoption.json).
Documented claims require official documentation. Limit normative claims to governing
text and reported claims to the original study. Derive results from exact qualified
premises. Retain failed and disputed cases and seek independent counterevidence.

Construct two tenants with equal local identifiers. Reverse the mapping, distinguish absent, null and unknown, test a split key and preserve relationship multiplicity across revisions.

## Proposed operations

- [preserve-key](fixtures/preserve-key/knowledge.json) — A projection retains uniqueness under this composite key only if every required component survives. No alternate key or functional dependency is assumed. The conflict case disputes `versionRequired`.
- [accept-addresses](fixtures/accept-addresses/knowledge.json) — Check the inclusive count of linked addresses. A missing relation is distinct from a supplied empty relation. The conflict case disputes `maximum`.
- [preserve-presence](fixtures/preserve-presence/knowledge.json) — The target must represent each source state independently and distinguish explicit unknown from omission when both are legal. The conflict case disputes `sourceNull`.
- [detect-name-reuse](fixtures/detect-name-reuse/knowledge.json) — Flag a rename when the same field ID survives in the next schema and a different field in the same record takes its old name. The conflict case disputes `fieldId`.
- [preserve-interval](fixtures/preserve-interval/knowledge.json) — Both mapped day numbers must fit the target calendar and the end must be on or after the start. A one-day interval is valid. The conflict case disputes `lastDay`.
- [preserve-address-links](fixtures/preserve-address-links/knowledge.json) — This order has exactly two different address identifiers, ship and bill. Compare both linked collections with the declared pair. Order may change. A missing collection, duplicate, substitution or extra identifier fails even if the supplied count is two. The conflict case disputes `size`.

The supported state models a premise inside a synthetic fixture only.
Source is SHA-256 of the compact, sorted JSON array containing the records array
and the sole operation definition, without a trailing newline. Recheck each premise
on correction, new edition, dispute, expiry or withdrawal.

## External scope

No peer release is required for the independent definitions in the current register.

R applies to the named combined output. C applies only when its condition is invoked.
Check the owner, edition, record revision, digest, rights, evidence and applicability
before using a peer. Missing or withdrawn premises withhold the dependent conclusion.

## Records and replay

Allocate opaque lowercase UUIDs without hyphens once. Use registry/entities/SHARD/ID.json
with the first two characters as SHARD. Retain prior IDs and directed changes.
Record leads in registry/candidates/, cutoffs and dispositions in registry/coverage/current.json
and immutable snapshots in registry/coverage/snapshots/. Store domain schemas in schemas/domain/,
plans in research/, SCES revisions in sces/records/ and permitted bytes in sces/artifacts/.

Use SCES at the [protected baseline](https://github.com/software-commons/.github/tree/ab26f278422772f2d9e5d4dd016407d14372a710)
and the [SCIRS standard](https://github.com/software-commons/.github/tree/6f4a00c43d0fa31469294469ce9df0bf785f534f).
Use Python 3.12 with pinned SCES requirements and Commons Engine 1.1.1 at
`a86b40ced8a6c064b47033a14bcfcbd16f16a35f`. With POLICY and STANDARD pointing to those checkouts
and BASE_SHA set to the trusted parent, run these commands in a POSIX shell.

```sh
python -I -B "$POLICY/tools/sces/validate.py" --repo . --base "$BASE_SHA" --repository software-commons/data-model-index
python -B -m unittest discover -s tests -v
for p in fixtures/*/; do
  python -B "$STANDARD/tools/qualification/knowledge.py" "$p" "${p}cases.json" --fixture
done
```

For a real selection freeze the source in an earlier commit, bind the exact report to
the protected knowledge workflow and replace the bootstrap restriction with active
selection verification. Require separate research, independent review and release
authority. Keep prior reports and reader pins available for historical replay.
