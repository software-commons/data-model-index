"""Compare two synthetic invoice revisions using distinct tokens for each field."""
import argparse
from pathlib import Path
import re
import sys

from commons_engine import Engine, VERSION, digest, encode, parse


V1 = {"f7": "amount", "f8": "tax"}
OPERATION = "detect-name-reuse"
FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / OPERATION / "knowledge.json"
PIN = "e6038ae38ea3df869b4378202fc193c643b7b2e620f4a05fd870dd5e34b693d5"


def _fields(model):
    if (type(model) is not dict or model.keys() != {"record", "schema", "fields"}
            or model["record"] != "invoice" or model["schema"] != "v2"):
        raise ValueError("Expected invoice v2 with exactly record, schema and fields")
    fields = model["fields"]
    if type(fields) is not dict or not 1 <= len(fields) <= 8:
        raise ValueError("Supply a map with one through eight fields")
    for key, name in fields.items():
        if type(key) is not str or not re.fullmatch(r"f[1-9][0-9]{0,5}", key):
            raise ValueError("Invalid field ID")
        if type(name) is not str or not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]{0,31}", name):
            raise ValueError("Invalid field name")
    if len(set(fields.values())) != len(fields):
        raise ValueError("Each name must identify only one field")
    return dict(sorted(fields.items()))


def _copy(source, target, row, by):
    """Copy the available values by one exact key. Never fill an unmatched field."""
    index = {key if by == "id" else name: name for key, name in target.items()}
    result = {}
    for key, name in source.items():
        match = index.get(key if by == "id" else name)
        if name in row and match is not None:
            result[match] = row[name]
    return result


def _trial(source, target, by):
    # A field's original ID is its distinct test value, independent of its label.
    original = {name: key for key, name in source.items()}
    copied = _copy(source, target, original, by)
    returned = _copy(target, source, copied, by)
    lost = sorted(set(source) - set(copied.values()))
    unfilled = [key for key, name in target.items() if name not in copied]
    wrong = [{"from": copied[name], "to": key} for key, name in target.items()
             if name in copied and copied[name] != key]
    return dict(original=original, copied=copied, returned=returned,
                lost=lost, unfilled=unfilled, misrouted=wrong,
                all_origins_preserved=not lost and not wrong,
                round_trip_equal=returned == original)


def _reuse(next_fields, evidence):
    """Apply the forward fixture to each distinct other field when possible."""
    gaps = []
    if evidence == "withdrawn":
        gaps.append("withdrawn premise")
    if "f7" not in next_fields:
        gaps.append("f7 absent")
    elif len(next_fields) == 1:
        gaps.append("no second field")
    checks = []
    if not gaps:
        with FIXTURE.open("rb") as stream:
            raw = stream.read(65537)
        if digest(raw) != PIN:
            raise ValueError("Invoice fixture digest changed")
        engine = Engine(parse(raw))
        for key, name in next_fields.items():
            if key != "f7":
                request = dict(id=evidence, record="invoice", schema="v2", retainedId="f7",
                               newName=next_fields["f7"], otherId=key, otherName=name)
                checks.append(dict(request=request, result=engine.run(OPERATION, **request)))
    return dict(operation=OPERATION, expected_sha256=PIN, evidence=evidence,
                gaps=gaps, checks=checks)


def compare(model, *, evidence="premise"):
    """Test directed token transfers under hypothetical stable IDs, without approval."""
    if VERSION != "1.1.1":
        raise ValueError("Use Commons Engine 1.1.1")
    if evidence not in ("premise", "conflict", "withdrawn"):
        raise ValueError("Unknown evidence selection")
    fields = _fields(model)
    directions = {"v1_to_v2": (V1, fields), "v2_to_v1": (fields, V1)}
    trials = {label: {by: _trial(source, target, by) for by in ("id", "name")}
              for label, (source, target) in directions.items()}
    return dict(synthetic=True, published=False, record="invoice", v1=dict(V1), v2=fields,
                hypothetical_transfers=trials, forward_reuse=_reuse(fields, evidence))


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("model", nargs="?", type=Path, help="local invoice v2 declaration")
    cli.add_argument("--evidence", choices=["premise", "conflict", "withdrawn"], action="append")
    cli.add_argument("--full", action="store_true", help="retain complete Engine answers")
    args = cli.parse_args()
    if args.evidence and len(args.evidence) > 1:
        cli.error("Supply --evidence at most once")
    evidence = args.evidence[0] if args.evidence else "premise"
    model = dict(record="invoice", schema="v2", fields={"f7": "tax", "f8": "amount"})
    try:
        if args.model is not None:
            if not args.model.is_file():
                raise ValueError("Supply a regular file")
            with args.model.open("rb") as stream:
                raw = stream.read(65537)
            if len(raw) > 65536:
                raise ValueError("Model exceeds 64 KiB")
            model = parse(raw)
        report = compare(model, evidence=evidence)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    if not args.full:
        for check in report["forward_reuse"]["checks"]:
            result = check["result"]
            check["result"] = {k: result[k] for k in ("value", "status", "unknown")}
    sys.stdout.buffer.write(encode(report))


if __name__ == "__main__":
    main()
