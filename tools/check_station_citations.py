"""Check the twenty byte ranges in the first GBFS station research records offline."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

RECORDS = Path(__file__).resolve().parents[1] / "sces" / "records"
SOURCES = {
    "2.3": "c69d2e63bcdc4de78115e5217cf1b08f",
    "3.0": "e1fa53a00a91491ba265a9466417a487",
}
CLAIMS = ("station-id-unique", "status-station-counterpart")
HEADER = "gbfs.md, 1-based inclusive lines and 0-based half-open raw bytes including line terminators. "
SPAN = re.compile(r"L([0-9]+)-L([0-9]+) \[([0-9]+),([0-9]+)\) SHA-256 ([a-f0-9]{64})\.")


def offsets(data):
    """Map one-based line numbers to offsets in the unmodified input."""
    starts = [0]
    starts.extend(match.end() for match in re.finditer(b"\n", data))
    if starts[-1] != len(data):
        starts.append(len(data))
    return starts


def check_locator(data, locator):
    if not locator.startswith(HEADER):
        raise ValueError("unrecognized citation header")
    fields = re.split(r"(?<=\.) ", locator[len(HEADER):])
    starts = offsets(data)
    previous = 0
    for field in fields:
        match = SPAN.fullmatch(field)
        if not match:
            raise ValueError("malformed citation range")
        first, last, begin, end = map(int, match.groups()[:4])
        if not previous < first <= last < len(starts):
            raise ValueError("unexpected citation lines")
        if (starts[first - 1], starts[last]) != (begin, end):
            raise ValueError("line and byte ranges disagree")
        if sha256(data[begin:end]).hexdigest() != match[5]:
            raise ValueError("citation digest differs")
        previous = last
    return len(fields)


def ref(kind, identifier):
    return {"kind": kind, "id": identifier, "revision": 1}


def read(kind, identifier):
    path = RECORDS / kind / (identifier + "--1.json")
    record = json.loads(path.read_bytes())
    if not ref(kind, identifier).items() <= record.items():
        raise ValueError("record identity differs")
    return record


def check_edition(version, data):
    source_id = SOURCES[version]
    source = read("source", source_id)
    if sha256(data).hexdigest() != source["captured_sha256"]:
        raise ValueError(f"expected the exact GBFS {version} document")
    counts = {}
    for topic in CLAIMS:
        identifier = f"gbfs-{version.replace('.', '-')}-{topic}"
        edge = read("dependency", identifier + "-text")
        if (edge["claim"] != ref("claim", identifier)
                or edge["basis"] != ref("source", source_id)
                or edge["relation"] != "support"):
            raise ValueError("unexpected evidence binding")
        n = check_locator(data, edge["citation"]["locator"])
        if n != 5:
            raise ValueError(f"expected five ranges for {identifier}")
        counts[identifier] = n
    return counts


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("v23", type=Path, help="GBFS 2.3 gbfs.md")
    cli.add_argument("v30", type=Path, help="GBFS 3.0 gbfs.md")
    args = cli.parse_args()
    counts = {}
    try:
        for edition, path in (("2.3", args.v23), ("3.0", args.v30)):
            if not path.is_file() or path.stat().st_size > 1_048_576:
                raise ValueError("expected a regular source document of at most 1 MiB")
            counts.update(check_edition(edition, path.read_bytes()))
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        cli.error(str(error))
    print(json.dumps({"matched_ranges": counts, "total": sum(counts.values())}, sort_keys=True))


if __name__ == "__main__":
    main()
