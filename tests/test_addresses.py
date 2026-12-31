"""Independent checks of the two synthetic address representations."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from commons_engine import encode
from examples import addresses


def checks(report):
    yield report["header_key"]
    yield report["bill_key"]
    for parent in report["parents"]:
        for name in ("nested_count", "flat_count", "pair"):
            yield parent[name]


class AddressTests(unittest.TestCase):
    def test_values_move_even_when_counts_and_ids_survive(self):
        report = addresses.compare()
        self.assertTrue(report["synthetic"])
        self.assertFalse(report["published"])
        self.assertEqual(report["case"], "position")
        self.assertIs(report["header_key"]["result"]["value"], True)
        self.assertIs(report["bill_key"]["result"]["value"], False)
        self.assertEqual([p["tenant"] for p in report["flat"]["headers"]], ["south", "north"])
        self.assertEqual([(p["tenant"], p["local"]) for p in report["parents"]],
                         [("north", "7"), ("south", "7")])
        self.assertEqual([(r["tenant"], r["local"], r["id"], r["value"])
                          for r in report["flat"]["links"]],
                         [("south", "7", "bill", "N-B"), ("south", "7", "ship", "S-S"),
                          ("north", "7", "bill", "S-B"), ("north", "7", "ship", "N-S")])
        for p, old, new in zip(report["parents"], ("N-B", "S-B"), ("S-B", "N-B"), strict=True):
            for metric in ("nested_count", "flat_count", "pair"):
                self.assertIs(p[metric]["result"]["value"], True)
            for direction, token in (("nested_to_flat", old), ("flat_to_nested", new)):
                self.assertIs(p[direction]["retained"], False)
                self.assertEqual(p[direction]["unmatched_known"], [dict(id="bill", value=token, copies=1)])

    def test_both_directions_and_local_scope(self):
        # North. Every change except the two-way reassignment leaves south intact.
        expected = {
            "position": (False, False, True, True),
            "scoped": (True, True, True, True),
            "duplicate": (True, False, False, False),
            "empty": (False, True, True, False),
            "absent": (False, True, False, False),
            "unknown": (None, None, True, True),
            "null": (False, False, True, True),
        }
        self.assertEqual(set(addresses.CASES), set(expected))
        for case, north in expected.items():
            with self.subTest(case=case):
                r = addresses.compare(case)
                self.assertIs(r["bill_key"]["result"]["value"], case != "position")
                for i, parent in enumerate(r["parents"]):
                    forward, reverse, count, pair = north if i == 0 or case == "position" else (True,) * 4
                    self.assertIs(parent["same_presence"], i != 0 or case != "absent")
                    self.assertIs(parent["nested_to_flat"]["retained"], forward)
                    self.assertIs(parent["flat_to_nested"]["retained"], reverse)
                    self.assertIs(parent["flat_count"]["result"]["value"], count)
                    self.assertIs(parent["pair"]["result"]["value"], pair)
                for item in checks(r):
                    self.assertEqual(item["result"]["status"], "unqualified")
                    self.assertIsNone(item["result"]["identity"]["approval"])
                    self.assertTrue(item["result"]["trace"])
        extra = addresses.compare("duplicate")["parents"][0]
        self.assertEqual(extra["flat_to_nested"]["unmatched_known"], [dict(id="bill", value="N-B", copies=1)])
        explicit = addresses.compare("null")["parents"][0]["flat_to_nested"]
        self.assertEqual(explicit["unmatched_known"], [dict(id="bill", value=None, copies=1)])
        hidden = addresses.compare("unknown")["parents"][0]["flat_to_nested"]
        self.assertEqual(hidden["unknown_source"], ["bill"])

    def test_small_bags_by_enumerating_unknown_completions(self):
        # Use a fresh token as well as every known value. Each omitted value varies independently.
        choices = [dict(id="bill", value=v) for v in ("a", "b", None)] + [dict(id="bill")]
        bags = [bag for n in range(3) for bag in combinations_with_replacement(choices, n)]

        def completions(bag):
            values = [[c["value"]] if "value" in c else ["a", "b", None, "fresh"] for c in bag]
            return [Counter(row) for row in product(*values)]

        for left, right in product(bags, repeat=2):
            outcomes = {a <= b for a in completions(left) for b in completions(right)}
            expected = next(iter(outcomes)) if len(outcomes) == 1 else None
            self.assertIs(addresses._contains(left, right)["retained"], expected, (left, right))
        self.assertIs(addresses._contains([dict(id="ship", value="a")],
                                          [dict(id="bill")])["retained"], False)

    def test_conflicting_and_withdrawn_inputs(self):
        disputed = addresses.compare(evidence="conflict")
        self.assertIsNone(disputed["header_key"]["result"]["value"])
        self.assertIs(disputed["bill_key"]["result"]["value"], False)
        fields = {"preserve-key": "versionRequired", "accept-addresses": "maximum",
                  "preserve-address-links": "size"}
        for check in checks(disputed):
            answer = check["result"]
            self.assertEqual(answer["status"], "conflicting")
            self.assertEqual(answer["unknown"], [dict(id="conflict", field=fields[check["operation"]])])
        self.assertIsNone(disputed["parents"][0]["pair"]["result"]["value"])
        rejected = addresses.compare("duplicate", evidence="conflict")["parents"][0]["pair"]["result"]
        self.assertIs(rejected["value"], False)
        self.assertEqual(rejected["status"], "conflicting")
        self.assertTrue(rejected["unknown"])
        with patch.object(addresses, "_load", side_effect=AssertionError):
            withdrawn = addresses.compare(evidence="withdrawn")
        for check in checks(withdrawn):
            self.assertEqual(check["skipped"], "withdrawn premise")
            self.assertNotIn("result", check)
        for a, b in zip(disputed["parents"], withdrawn["parents"], strict=True):
            for key in ("nested_to_flat", "flat_to_nested"):
                self.assertEqual(a[key], b[key])

    def test_reader_and_fixture_pins(self):
        with patch.object(addresses, "VERSION", "other"):
            with self.assertRaises(ValueError):
                addresses.compare()
        for op in addresses.PINS:
            with patch.dict(addresses.PINS, {op: "0" * 64}):
                with self.assertRaises(ValueError):
                    addresses.compare()

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, "-B", "-m", "examples.addresses", *args],
                                  cwd=Path(__file__).resolve().parents[1], capture_output=True)

        for args, expected in [
            ((), addresses.compare(full=False)),
            (("unknown", "conflict", "--full"), addresses.compare("unknown", evidence="conflict")),
            (("absent", "withdrawn"), addresses.compare("absent", evidence="withdrawn")),
        ]:
            proc = run(*args)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(proc.stdout, encode(expected))
        for args in [("missing",), ("scoped", "premise", "conflict"), ("--fu",)]:
            proc = run(*args)
            self.assertNotEqual(proc.returncode, 0)
            self.assertFalse(proc.stdout)


if __name__ == "__main__":
    unittest.main()
