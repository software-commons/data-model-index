"""Recompute the retained visit study's examples and citation links offline."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "sces/records"
STUDY = ROOT / "sces/artifacts/gtfs-visit-review"
SNAPSHOTS = {
    "b7763053cd00f581e402e2742995107d9820bac6": (7, 80, 22),
    "68a4380eff479acf29f8feaa48eb002706f1868c": (9, 113, 29),
}


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


class VisitResearchTests(unittest.TestCase):
    def test_edition_specific_leads(self):
        frozen = load(ROOT / "registry/coverage/snapshots/gtfs-visit-01.json")
        self.assertEqual(len(set(frozen["leads"])), 6)
        linked = {}
        for key in frozen["leads"]:
            lead = load(ROOT / "registry/candidates" / key[:2] / f"{key}.json")
            self.assertEqual((lead["id"], lead["status"]), (key, "provisional"))
            self.assertTrue(lead["claims"])
            for name, expected in lead["claims"].items():
                self.assertNotIn(name, linked)
                file = RECORDS / "claim" / f"{name}--1.json"
                self.assertEqual(digest(file), expected)
                claim = load(file)
                self.assertEqual(claim["scope"], lead["scope"])
                self.assertEqual((claim["subject"], claim["id"], claim["revision"]), (key, name, 1))
                linked[name] = expected

        citations = load(STUDY / "citations-1.json")
        bound = {}
        for edition in citations["snapshots"]:
            commit = edition["commit"]
            lines = set()
            ranges = 0
            for name, entry in edition["bindings"].items():
                self.assertNotIn(name, bound)
                bound[name] = entry["claim_sha256"]
                claim = load(RECORDS / "claim" / f"{name}--1.json")
                self.assertEqual(claim["scope"]["revision"], "GTFS+" + commit)
                edge = RECORDS / "dependency" / f"{name}-text--1.json"
                self.assertEqual(digest(edge), entry["dependency_sha256"])
                self.assertEqual(load(edge)["claim"], {"id": name, "kind": "claim", "revision": 1})
                for start, end in entry["matches"]:
                    self.assertTrue(1 <= start <= end <= edition["document_lines"])
                    lines.update(range(start, end + 1))
                    ranges += 1
            self.assertEqual((len(edition["bindings"]), ranges, len(lines)), SNAPSHOTS[commit])
        self.assertEqual(bound, linked)
        self.assertEqual(len(bound), 16)
        logical = citations["logical_cases"]
        self.assertEqual(logical["path"], "sces/artifacts/gtfs-visit-review/logical-cases-1.json")
        self.assertEqual(digest(STUDY / "logical-cases-1.json"), logical["sha256"])

    def test_destination_swap_preserves_totals(self):
        sample = load(STUDY / "logical-cases-1.json")["common"]
        rows = sample["visits"]
        visits = {(trip, seq): stop for trip, seq, stop in rows}
        self.assertEqual(len(visits), len(rows))
        self.assertEqual(len(visits), sample["distinct"]["tn"])
        repeated = Counter((trip, stop) for trip, _, stop in rows)
        self.assertEqual(len(repeated), sample["distinct"]["ts"])
        self.assertEqual(repeated["T", "A"], 2)
        changed = visits.copy()
        a, b = ("T", 5), ("U", 5)
        changed[a], changed[b] = visits[b], visits[a]
        self.assertEqual(Counter(changed.values()), Counter(visits.values()))
        self.assertEqual(visits.keys(), changed.keys())
        diff = sorted(key for key in visits if visits[key] != changed[key])
        self.assertEqual(diff, [a, b])
        self.assertEqual([list(k) for k in diff], sample["swap_at_5"]["changed_keys"])

    def test_stop_clause_is_narrower_than_the_row_check(self):
        cases = load(STUDY / "logical-cases-1.json")["B_stop_group_zone"]
        self.assertEqual(len(cases), 8)
        for s, g, z in product((0, 1), repeat=3):
            result = cases[f"{s}{g}{z}"]
            self.assertIs(result["stop_clause"], bool(s) == (g == z == 0))
            self.assertIs(result["all_three_clauses"], s + g + z == 1)
        # Two alternatives together satisfy the stop field in isolation.
        self.assertTrue(cases["011"]["stop_clause"])
        self.assertFalse(cases["011"]["all_three_clauses"])
