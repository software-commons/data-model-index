# What comes back after a field swap?

In this fictional invoice, version 1 has two fields. The field ID identifies
the meaning. Assume that a surviving ID still means the same thing, even
when its name changes. The examples test that assumption with tokens.
They contain no actual invoices and issue no migration decision.

Use [Commons Engine 1.1.1](../ADOPTION.md#records-and-replay) from the
repository root. No network or other index is required.

```sh
python -B -m examples.invoice
```

The default example swaps the names in version 2. To follow a value,
put each field's own ID into its value slot in the starting row.
Here is the first copy from v1 to v2.

| Destination ID | Name in v1 | Name in v2 | Token copied by ID | Token copied by name |
| --- | --- | --- | --- | --- |
| f7 | amount | tax | f7 | f8 |
| f8 | tax | amount | f8 | f7 |

Both methods can reconstruct the original row by copying back the same
way. But a reader using names alone sees f8's token where f7's belongs.
Look at `hypothetical_transfers.v1_to_v2.name`. Its `round_trip_equal`
is true and `all_origins_preserved` is false. The two `misrouted`
entries identify the source and destination IDs.

## Add a field and reverse the question

Save this complete declaration in a local file named `invoice.json`.

```json
{"record":"invoice","schema":"v2","fields":{"f7":"net","f8":"tax","f9":"amount"}}
```

```sh
python -B -m examples.invoice invoice.json --full
python -B -m examples.invoice invoice.json --evidence conflict
python -B -m examples.invoice invoice.json --evidence withdrawn
```

* From **v1 to v2**, an ID copy carries both values. Destination f9 has
  no source and appears in `unfilled`. A name copy sends f7's value to f9.
* From **v2 to v1**, start a fresh test with a distinct token for each of
  the three fields. Copying by ID loses f9. Copying by name loses f7
  and puts f9's value in f7.
* **The return step** uses only the
  values that survived the first copy. Compare `original`, `copied`
  and `returned` by name within the appropriate revision. Unmatched
  values never acquire defaults. `lost` lists source IDs that have no
  destination under this rule. A source survives in its own field
  only when neither lost nor misrouted. Target completeness is separate.

## Interpret the Engine check

The [0.1.0 rule](../fixtures/detect-name-reuse/knowledge.json) applies
only to invoice f7, formerly named `amount`, in the forward schema change.
The client tests each other v2 field separately. For the added field
example, the f8 comparison is false and the f9 comparison is true.
These results are unqualified. A false result for one pair does not
establish safety for any other pair or operation.

The `conflict` record disputes the old field ID. Both comparisons carry
the conflict and report `fieldId` in `unknown`. The f8 result remains
false because its name is `tax`. The f9 result becomes null. The
`withdrawn` option simulates a withdrawal by skipping the Engine check.
A missing f7 or lack of a second field also leaves a gap. Check
`forward_reuse.gaps` before interpreting an empty list of checks.
These scenarios leave the hypothetical token transfers unchanged.
No reverse fixture conclusion follows from a forward check.

Supply `--evidence` at most once. Omitting it selects `premise`.
Repeating it, even with the same value, stops the command before it
reads a model or fixture. A later flag cannot undo a withdrawal.

The default report includes requests, values, status and gaps.
Use `--full` for identities, explanations, evidence and traces. Python
callers can use `examples.invoice.compare(model, evidence="premise")`
for the complete report. The input must have exactly the three keys
shown above. Supply one to eight fields in a UTF-8 JSON file of at most
64 KiB. Each ID is a lowercase `f` followed by one to six decimal ASCII
digits without leading zeros. Each name starts with an ASCII letter,
followed by up to 31 ASCII letters, digits or underscores. Names must
be unique. Comparisons are case sensitive. Duplicate keys and invalid
files stop the command without a report.

This example assumes direct copying, unique IDs and one-to-one matches.
It does not check field types, units, computations, financial meaning,
actual identity history or requirements for filling new fields.
