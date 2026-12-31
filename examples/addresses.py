"""Follow address values from two nested orders to a flat relation."""
import argparse
from collections import Counter, defaultdict, deque
from pathlib import Path
import sys

from commons_engine import Engine, VERSION, digest, encode, parse


ROOT = Path(__file__).resolve().parents[1] / "fixtures"
PINS = {
    "preserve-key": "39ff253aa858d6d6f6c29edb0b11fa06e136205bf2217a97f19bed9be1985998",
    "accept-addresses": "bdbd82a78af8a42bfe5321e79dc7d90dfeba533d29f90955d9124a337c61d4de",
    "preserve-address-links": "9e3983414bf611609e9f48e18791d24efb0899847abddd39c05e5c5d660618a1",
}
CASES = ("position", "scoped", "duplicate", "empty", "absent", "unknown", "null")
EVIDENCE = ("premise", "conflict", "withdrawn")


def _orders():
    return [
        dict(tenant=tenant, local="7", addresses=[
            dict(id="ship", value=prefix + "-S"), dict(id="bill", value=prefix + "-B")])
        for tenant, prefix in (("north", "N"), ("south", "S"))
    ]


def _key(row):
    return row["tenant"], row["local"]


def _flatten(orders, case, bill_columns):
    """Emit headers in reverse order. Only the positional bill join drops tenant."""
    def join_key(row):
        return tuple(row[name] for name in bill_columns)

    bills = defaultdict(deque)
    for order in orders:
        for child in order["addresses"]:
            if child["id"] == "bill":
                bills[join_key(order)].append(child)
    headers, links = [], []
    for order in reversed(orders):
        parent = dict(tenant=order["tenant"], local=order["local"])
        north = parent["tenant"] == "north"
        headers.append(dict(**parent, present=not (north and case == "absent")))
        if north and case in ("absent", "empty"):
            continue
        for child in reversed(order["addresses"]):
            if child["id"] == "bill":
                child = bills[join_key(parent)].popleft()
            link = dict(**parent, **child)
            if north and child["id"] == "bill":
                if case == "duplicate":
                    links.append(link.copy())
                elif case == "unknown":
                    del link["value"]
                elif case == "null":
                    link["value"] = None
            links.append(link)
    return dict(headers=headers, links=links)


def _contains(source, target):
    """Does the target retain every source occurrence under this parent?"""
    # Unknown values have a known address ID. A target unknown can account for
    # at most one unmatched occurrence of that ID, never for another ID.
    def known(rows):
        return Counter((r["id"], r["value"]) for r in rows if "value" in r)

    def count(rows):
        return Counter(r["id"] for r in rows)

    missing = known(source) - known(target)
    unknown = Counter(r["id"] for r in target if "value" not in r)
    need = Counter(key for key, _ in missing.elements())
    if count(source) - count(target) or need - unknown:
        answer = False
    elif missing or any("value" not in r for r in source):
        answer = None
    else:
        answer = True
    return dict(retained=answer, unmatched_known=[
        dict(id=key, value=value, copies=n) for (key, value), n in missing.items()
    ], unknown_source=[r["id"] for r in source if "value" not in r],
        unknown_target=[r["id"] for r in target if "value" not in r])


def _load(operation):
    with (ROOT / operation / "knowledge.json").open("rb") as stream:
        raw = stream.read(65537)
    if digest(raw) != PINS[operation]:
        raise ValueError(f"Changed fixture for {operation}")
    return Engine(parse(raw))


def compare(case="position", *, evidence="premise", full=True):
    """Compare two fixed synthetic revisions. Return no aggregate approval."""
    if VERSION != "1.1.1":
        raise ValueError("Use Commons Engine 1.1.1")
    if case not in CASES or evidence not in EVIDENCE:
        raise ValueError("Unknown case or evidence choice")
    engines = {} if evidence == "withdrawn" else {op: _load(op) for op in PINS}

    def check(operation, **inputs):
        if not engines:
            return dict(operation=operation, inputs=inputs, skipped="withdrawn premise")
        request = dict(id=evidence, **inputs)
        answer = engines[operation].run(operation, **request)
        if not full:
            answer = {k: answer[k] for k in ("status", "value", "unknown")}
        return dict(operation=operation, request=request, result=answer)

    nested = _orders()
    bill_columns = ("local",) if case == "position" else ("tenant", "local")
    flat = _flatten(nested, case, bill_columns)
    parents = []
    for order in nested:
        parent = _key(order)
        header, = [row for row in flat["headers"] if _key(row) == parent]
        before = order["addresses"]
        after = [row for row in flat["links"] if _key(row) == parent]
        parents.append(dict(
            tenant=order["tenant"], local=order["local"],
            nested_to_flat=_contains(before, after),
            flat_to_nested=_contains(after, before),
            same_presence=header["present"],
            nested_count=check("accept-addresses", count=len(before), present=True),
            flat_count=check("accept-addresses", count=len(after), present=header["present"]),
            pair=check("preserve-address-links", present=header["present"], count=len(after),
                       sourceChildren=[c["id"] for c in before], targetChildren=[c["id"] for c in after]),
        ))
    return dict(
        synthetic=True, published=False, case=case, evidence=evidence, nested=nested, flat=flat,
        header_key=check("preserve-key", tenant=True, local=True, version=False),
        bill_key=check("preserve-key", tenant="tenant" in bill_columns, local=True, version=False),
        parents=parents,
    )


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("case", nargs="?", choices=CASES, default="position")
    cli.add_argument("evidence", nargs="?", choices=EVIDENCE, default="premise")
    cli.add_argument("--full", action="store_true", help="include complete Engine answers")
    args = cli.parse_args()
    try:
        report = compare(args.case, evidence=args.evidence, full=args.full)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    sys.stdout.buffer.write(encode(report))


if __name__ == "__main__":
    main()
