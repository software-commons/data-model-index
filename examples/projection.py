"""Map exact projections and symbolic state codes to two synthetic 0.1.0 requests."""

from hashlib import sha256
from pathlib import Path
import sys

from commons_engine import Engine, VERSION, encode, parse


ROOT = Path(__file__).resolve().parents[1] / "fixtures"
PINS = {
    "preserve-key": "39ff253aa858d6d6f6c29edb0b11fa06e136205bf2217a97f19bed9be1985998",
    "preserve-presence": "6b9271516bb33bb81a32024155f7da4bcfc35ded79ff966185a3e3caf2595e00",
}
COLUMNS = ("tenant", "local", "version")


def fixture(operation):
    data = (ROOT / operation / "knowledge.json").read_bytes()
    if VERSION != "1.1.1" or sha256(data).hexdigest() != PINS[operation]:
        raise ValueError("The reader or synthetic projection example has changed")
    return Engine(parse(data))


def key_flags(columns):
    """Project these coordinates without altering any value."""
    if type(columns) is not tuple or any(type(c) is not str or c not in COLUMNS for c in columns):
        raise ValueError("Expected a tuple of known columns")
    if len(set(columns)) != len(columns):
        raise ValueError("Duplicate output column")
    return {name: name in columns for name in COLUMNS}


def presence_flags(*, omission, unknown, null):
    """Use symbolic codes. None means there is no code for that source state."""
    for value in (omission, unknown, null):
        if value is not None and (type(value) is not str or not value):
            raise ValueError("Expected a nonempty code or None")
    # Omission and explicit unknown are legal in both records. Whether
    # null is also legal depends on a separate, potentially disputed fact.
    return {
        "omission": omission is not None,
        "unknown": unknown is not None,
        "distinct": None not in (omission, unknown) and omission != unknown,
        "null": null is not None and null not in (omission, unknown),
    }


def key_witness(columns):
    """Show what happens to one concrete pair. Other pairs can behave differently."""
    rows = [dict(tenant=tenant, local="7", version="1") for tenant in ("north", "south")]
    projected = [[row[field] for field in columns] for row in rows]
    return dict(source=rows, projected=projected, collide=projected[0] == projected[1])


def decode(codes, states):
    """Try to recover each named state, retaining every ambiguous or missing code."""
    missing = []
    inverse = {}
    for state in states:
        code = codes[state]
        if code is None:
            missing.append(state)
        else:
            inverse.setdefault(code, []).append(state)
    ambiguous = {code: names for code, names in inverse.items() if len(names) > 1}
    return dict(states=list(states), missing=missing, ambiguous=ambiguous,
                recoverable=not missing and not ambiguous)


def demonstrate():
    key = fixture("preserve-key")
    presence = fixture("preserve-presence")
    examples = []
    for record in ("premise", "conflict"):
        for columns in (("local",), ("local", "tenant"), COLUMNS):
            inputs = dict(id=record, **key_flags(columns))
            examples.append(dict(columns=list(columns), operation="preserve-key", inputs=inputs,
                                 pair=key_witness(columns),
                                 result=key.run("preserve-key", **inputs)))
        for other, marker in (("absent", "empty"), ("unspecified", None),
                              ("unspecified", "absent"), ("unspecified", "empty")):
            codes = dict(omission="absent", unknown=other, null=marker)
            inputs = dict(id=record, **presence_flags(**codes))
            examples.append(dict(codes=codes, operation="preserve-presence", inputs=inputs,
                                 known_states=decode(codes, ("omission", "unknown")),
                                 if_null_allowed=decode(codes, ("omission", "unknown", "null")),
                                 result=presence.run("preserve-presence", **inputs)))
    return dict(synthetic=True, published=False, examples=examples)


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("This example takes no arguments")
    sys.stdout.buffer.write(encode(demonstrate()))
