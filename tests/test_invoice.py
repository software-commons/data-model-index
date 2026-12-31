"""Offline invoice comparison against independent pairwise field intersections."""
from itertools import combinations, permutations
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from commons_engine import encode, parse
from examples import invoice


def model(fields):
    return dict(record="invoice", schema="v2", fields=fields)


class InvoiceTests(unittest.TestCase):
    def test_round_trip_can_hide_two_wrong_fields(self):
        change = model({"f7": "tax", "f8": "amount"})
        report = invoice.compare(change)
        self.assertTrue(report["synthetic"])
        self.assertFalse(report["published"])
        self.assertTrue(report["forward_reuse"]["checks"][0]["result"]["value"])
        for routes in report["hypothetical_transfers"].values():
            self.assertTrue(routes["id"]["all_origins_preserved"])
            self.assertFalse(routes["name"]["all_origins_preserved"])
            self.assertEqual(routes["name"]["misrouted"],
                             [{"from": "f8", "to": "f7"}, {"from": "f7", "to": "f8"}])
            self.assertTrue(routes["name"]["round_trip_equal"])

    def test_added_field_lost_in_reverse_and_identity_disputed(self):
        change = model({"f7": "net", "f8": "tax", "f9": "amount"})
        a = invoice.compare(change)
        b = invoice.compare(change, evidence="conflict")
        paths = a["hypothetical_transfers"]
        self.assertEqual(paths, b["hypothetical_transfers"])
        self.assertEqual(paths["v1_to_v2"]["id"]["unfilled"], ["f9"])
        self.assertEqual(paths["v1_to_v2"]["id"]["lost"], [])
        self.assertEqual(paths["v2_to_v1"]["id"]["lost"], ["f9"])
        self.assertEqual(paths["v2_to_v1"]["name"]["lost"], ["f7"])
        self.assertEqual(paths["v1_to_v2"]["name"]["misrouted"], [{"from": "f7", "to": "f9"}])
        results = [row["result"] for row in b["forward_reuse"]["checks"]]
        self.assertEqual([r["value"] for r in results], [False, None])
        for r in results:
            self.assertEqual(r["unknown"], [{"id": "conflict", "field": "fieldId"}])
            self.assertEqual(r["status"], "conflicting")

    def test_missing_fields_and_withdrawal(self):
        with patch.object(invoice, "Engine", side_effect=AssertionError):
            for fields, evidence, gaps in [
                ({"f7": "net"}, "premise", ["no second field"]),
                ({"f8": "amount"}, "premise", ["f7 absent"]),
                ({"f8": "amount"}, "withdrawn", ["withdrawn premise", "f7 absent"]),
                ({"f7": "net", "f8": "amount"}, "withdrawn", ["withdrawn premise"]),
            ]:
                report = invoice.compare(model(fields), evidence=evidence)
                self.assertEqual(report["forward_reuse"]["checks"], [])
                self.assertEqual(report["forward_reuse"]["gaps"], gaps)
                self.assertEqual(len(report["hypothetical_transfers"]), 2)

    def expected(self, result, by, source, target):
        pairs = {(i, j) for i in source for j in target
                 if (i == j if by == "id" else source[i] == target[j])}
        missing = sorted(set(source) - {i for i, _ in pairs})
        wrong = {(i, j) for i, j in pairs if i != j}
        self.assertEqual(result["lost"], missing)
        self.assertEqual(result["unfilled"], sorted(set(target) - {j for _, j in pairs}))
        self.assertEqual({(r["from"], r["to"]) for r in result["misrouted"]}, wrong)
        self.assertEqual(result["original"], {name: i for i, name in source.items()})
        self.assertEqual(result["copied"], {target[j]: i for i, j in pairs})
        self.assertEqual(result["returned"], {source[i]: i for i, _ in pairs})
        self.assertIs(result["round_trip_equal"], not missing)
        self.assertIs(result["all_origins_preserved"], not missing and not wrong)

    def test_mappings(self):
        count = requests = 0
        first = {"f7": "amount", "f8": "tax"}
        for size in (1, 2, 3):
            for ids in combinations(("f7", "f8", "f9"), size):
                for names in permutations(("amount", "tax", "net", "Amount"), size):
                    fields = dict(zip(ids, names))
                    report = invoice.compare(model(fields))
                    self.assertEqual(report, invoice.compare(model(dict(reversed(list(fields.items()))))))
                    paths = report["hypothetical_transfers"]
                    for by in ("id", "name"):
                        self.expected(paths["v1_to_v2"][by], by, first, fields)
                        self.expected(paths["v2_to_v1"][by], by, fields, first)
                    rows = report["forward_reuse"]["checks"]
                    peers = sorted(set(fields) - {"f7"}) if "f7" in fields else []
                    self.assertEqual([r["request"]["otherId"] for r in rows], peers)
                    for row in rows:
                        answer = row["result"]
                        self.assertEqual(answer["status"], "unqualified")
                        self.assertIsNone(answer["identity"]["approval"])
                        self.assertTrue(answer["trace"])
                        self.assertIs(answer["value"], fields[row["request"]["otherId"]] == "amount")
                    count += 1
                    requests += len(rows)
        self.assertEqual((count, requests), (72, 72))

    def test_reject_unusable_inputs(self):
        good = model({"f7": "net", "f9": "amount"})
        for bad in (None, [], {}, dict(good, record="payment"), dict(good, schema="v1"),
                    dict(good, approval=True), model(None), model({}), model(["f7"]),
                    model({"f7": "net", "f8": "net"}), model({"f7": 0}),
                    model({"f7": "net "}), model({"f7": "a" * 33}), model({"f01": "net"}),
                    model({"f1000000": "net"}), model({1: "net"}), model({"f7": []}),
                    model({"f" + str(i): "v" + str(i) for i in range(1, 10)})):
            with self.assertRaises(ValueError):
                invoice.compare(bad)
        with self.assertRaises(ValueError):
            invoice.compare(good, evidence="unknown")
        with patch.object(invoice, "VERSION", "1.2.1"), self.assertRaises(ValueError):
            invoice.compare(good)
        with patch.object(invoice, "PIN", "0" * 64), patch.object(invoice, "parse",
                side_effect=AssertionError), self.assertRaises(ValueError):
            invoice.compare(good)

    def test_repeated_evidence_stops_before_input(self):
        for first in ("premise", "conflict", "withdrawn"):
            for last in ("premise", "conflict", "withdrawn"):
                with self.subTest(first=first, last=last):
                    args = ["invoice", "--evidence", first, "model.json", "--full", "--evidence=" + last]
                    with (patch.object(sys, "argv", args), patch.object(sys, "stderr") as errors,
                          patch.object(Path, "is_file") as stat, patch.object(Path, "open") as opened,
                          patch.object(invoice, "compare") as compare, self.assertRaises(SystemExit) as exc):
                        invoice.main()
                    self.assertEqual(exc.exception.code, 2)
                    self.assertIn("Supply --evidence at most once", str(errors.write.call_args_list))
                    stat.assert_not_called()
                    opened.assert_not_called()
                    compare.assert_not_called()

    def test_cli(self):
        cmd = [sys.executable, "-B", "-m", "examples.invoice"]
        compact = parse(subprocess.check_output(cmd, timeout=30))
        row = compact["forward_reuse"]["checks"][0]
        self.assertEqual(row["result"], {"value": True, "unknown": [], "status": "unqualified"})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "model.json"
            change = model({"f7": "net", "f8": "tax", "f9": "amount"})
            path.write_bytes(encode(change))
            output = subprocess.check_output([*cmd, path, "--evidence", "conflict", "--full"],
                                             timeout=30)
            self.assertEqual(parse(output), invoice.compare(change, evidence="conflict"))
            for raw in (b"\xff", b'{"record":"invoice","schema":"v2","fields":{"f7":"a","f7":"b"}}',
                        b"[" * 1500 + b"]" * 1500, encode(change).ljust(65537, b" ")):
                path.write_bytes(raw)
                bad = subprocess.run([*cmd, path], capture_output=True, timeout=30)
                self.assertEqual((bad.returncode, bad.stdout), (2, b""))
                self.assertNotIn(b"Traceback", bad.stderr)


if __name__ == "__main__":
    unittest.main()
