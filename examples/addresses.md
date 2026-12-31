# Which order owns the billing address?

Two fictional tenants each have order 7. Each order contains two addresses
identified within that order as `ship` and `bill`. The strings below stand for
address values. The parent key is the exact pair of tenant and local number.
Assume a direct copy with no changes to these identifiers or values.

From the repository root, use [Commons Engine 1.1.1](../ADOPTION.md#records-and-replay).

```sh
python -B -m examples.addresses
python -B -m examples.addresses scoped
```

The [example](addresses.py) writes a flat header table in reverse parent
order, south before north. Each header records whether its address relation
is present. A separate table holds the links, each carrying its parent key,
address ID and value.

| Parent | Original ship | Original bill | Bill by position | Bill by scoped key |
| --- | --- | --- | --- | --- |
| north, 7 | N-S | N-B | S-B | N-B |
| south, 7 | S-S | S-B | N-B | S-B |

The default `position` case collects bills in input order by local number
alone. Both bills enter the same queue. The first output header, south,
takes the first bill, north's N-B. The next takes S-B. Shipping values
stay with their own orders. The `scoped` case groups bills by both tenant
and local number. Each header then draws from its own queue.

## Read a counterexample

Compare `nested` with `flat.links`. All four values survive globally.
Both headers still carry the full key. Each parent has two links with the
expected IDs. Only `bill_key` reports the dropped key component. The
value comparisons in `parents` show the actual consequences.

For north, `nested_to_flat.unmatched_known` lists N-B, the value that
failed to arrive. In the reverse comparison, `flat_to_nested.unmatched_known`
lists S-B, a value with no matching occurrence in north's original links.
Each direction starts from one of the two representations. The reverse
question checks whether the original contains every output occurrence.
It does not run a repair or use the wrong join again.

## Try each boundary

Replace `scoped` in the command with any case below. The table describes
north under the `premise` record. South changes only in `position`.

| Case | What changes | Nested to flat retained | Flat to nested retained | Flat count accepted | Pair matches |
| --- | --- | --- | --- | --- | --- |
| `scoped` | Order only | true | true | true | true |
| `position` | Billing values exchanged | false | false | true | true |
| `duplicate` | Extra copy of N-B | true | false | false | false |
| `empty` | Supplied empty collection | false | true | true | false |
| `absent` | Relation omitted | false | true | false | false |
| `unknown` | Bill present, value unobserved | null | null | true | true |
| `null` | Bill value explicitly null | false | false | true | true |

A direction retains every link if the destination contains at least as
many copies of each address ID and value under that parent. Order is
irrelevant. An empty input contributes no links to lose, so the reverse
check is true for both `empty` and `absent`. Inspect `same_presence`
separately. The nested relation is always present.

An omitted `value` key denotes one unobserved value. JSON null in that key
denotes a known, literal null. Unknowns vary independently. A target
unknown could cover one unmatched value of its own ID. It cannot cover a
different ID or two missing copies. A definite shortfall gives false.
Where the answer depends on an unobserved value, `retained` is null.
Check `unknown_source` and `unknown_target` before interpreting unmatched
values as losses.

## Separate the fixture answers from the observed values

```sh
python -B -m examples.addresses position conflict --full
python -B -m examples.addresses duplicate conflict
python -B -m examples.addresses scoped withdrawn
```

The three synthetic 0.1.0 operations address different questions.

* [Key projection](../fixtures/preserve-key/knowledge.json) checks which
  columns remain in the headers and the billing lookup. Neither keeps a
  version column. The disputed version requirement leaves the header
  answer open. Omitting the required tenant still gives false.
* [Cardinality](../fixtures/accept-addresses/knowledge.json) checks
  presence and the actual link count on each side. Its disputed field
  is the maximum. The supported range is zero through two inclusive.
* [Address links](../fixtures/preserve-address-links/knowledge.json)
  compares the nested and flat IDs with the required pair using flat
  presence and count. It never sees the values. A duplicate fails the
  pair test even when the required size is disputed.

The compact JSON includes each request, value, status and unknown fields.
A definite Boolean can still carry a conflict. Use `--full` for complete
results or call `examples.addresses.compare("position", evidence="conflict")`
in Python. The `withdrawn` option simulates unavailable evidence by skipping
all fixture calls. The separate comparisons of the synthetic links remain
available in every mode.

These fixed examples assume one surviving header per key and no orphan
links. They do not establish that a key is valid in other data, specify a
general join or resolve any real address, migration or release decision.
