"""Boundary checks for the two synthetic 0.1.0 operations only."""
import copy
import hashlib
import itertools
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from examples import projection

from commons_engine import Engine, parse


ROOT = Path(__file__).resolve().parents[1]
BITS = (False, True)


def read_example(op):
    return parse((ROOT / "fixtures" / op / "knowledge.json").read_bytes())


def check_result(test, doc, op, inputs, expected, status, field=None):
    result = Engine(doc).run(op, **inputs)
    test.assertIs(result["value"], expected)
    test.assertEqual(result["status"], status)
    test.assertEqual(result["unknown"], [{"id": inputs["id"], "field": field}] if field else [])
    test.assertEqual(result["explanation"], doc["coverage"]["scope"])
    test.assertEqual(result["trace"], [{
        "identity": result["identity"],
        "evidence": {k: doc["evidence"][k] for k in ("fixture", inputs["id"])},
    }])
    test.assertIsNone(result["identity"]["approval"])


class ProjectionTests(unittest.TestCase):
    def test_exact_record_inputs_and_gaps(self):
        # Both examples require the first two components. The third is
        # optional on premise and disputed on conflict. Distinct applies
        # to omission and unknown in the presence example.
        for op, names, field in (
            ("preserve-key", ("tenant", "local", "version"), "versionRequired"),
            ("preserve-presence", ("omission", "unknown", "null", "distinct"), "sourceNull"),
        ):
            doc = read_example(op)
            withdrawn = copy.deepcopy(doc)
            withdrawn["evidence"]["premise"]["status"] = "withdrawn"
            for bits in itertools.product(BITS, repeat=len(names)):
                inputs = dict(zip(names, bits))
                intact = bits[0] and bits[1] and inputs.get("distinct", True)
                uncertain = None if intact and not bits[2] else intact
                with self.subTest(op=op, bits=bits):
                    check_result(self, doc, op, dict(inputs, id="premise"), intact, "unqualified")
                    check_result(self, doc, op, dict(inputs, id="conflict"), uncertain, "conflicting", field)
                    check_result(self, withdrawn, op, dict(inputs, id="premise"), uncertain, "unresolved", field)

    def test_nonempty_keys_against_binary_row_pairs(self):
        op = "preserve-key"
        names = ("tenant", "local", "version")
        triples = list(itertools.product(BITS, repeat=3))
        for required in triples:
            if not any(required):
                continue
            doc = read_example(op)
            record = next(r for r in doc["records"] if r["id"] == "premise")
            for name, flag in zip(names, required):
                record["facts"][name + "Required"]["value"] = flag
            raw = json.dumps([doc["records"], doc["rules"]["operations"][op]],
                             sort_keys=True, separators=(",", ":")).encode()
            doc["source"] = hashlib.sha256(raw).hexdigest()
            for retained in triples:
                with self.subTest(required=required, retained=retained):
                    collision = any(
                        tuple(itertools.compress(a, required)) != tuple(itertools.compress(b, required))
                        and tuple(itertools.compress(a, retained)) == tuple(itertools.compress(b, retained))
                        for a, b in itertools.combinations(triples, 2)
                    )
                    inputs = dict(zip(names, retained), id="premise")
                    check_result(self, doc, op, inputs, not collision, "unqualified")


class ProjectionExampleTests(unittest.TestCase):
    def test_presence_against_recoverable_states(self):
        reader = projection.fixture("preserve-presence")
        for marks in itertools.product((None, "A", "B", "C"), repeat=3):
            codes = dict(zip(("omission", "unknown", "null"), marks))
            flags = projection.presence_flags(**codes)

            def recoverable(count):
                # Each legal state must decode to its original index.
                decoder = {mark: index for index, mark in enumerate(marks[:count]) if mark is not None}
                return all(decoder.get(marks[i]) == i for i in range(count))

            with self.subTest(codes=codes):
                base = recoverable(2)
                disputed = base if base == recoverable(3) else None
                for record, expected, status in (
                    ("premise", base, "unqualified"),
                    ("conflict", disputed, "conflicting"),
                ):
                    answer = reader.run("preserve-presence", id=record, **flags)
                    self.assertIs(answer["value"], expected)
                    self.assertEqual(answer["status"], status)
                    self.assertEqual(answer["unknown"], (
                        [{"id": record, "field": "sourceNull"}] if record == "conflict" else []
                    ))

    def test_order_and_scope(self):
        reader = projection.fixture("preserve-key")
        for length in range(4):
            for columns in itertools.permutations(projection.COLUMNS, length):
                flags = projection.key_flags(columns)
                answer = reader.run("preserve-key", id="premise", **flags)
                self.assertIs(answer["value"], {"tenant", "local"}.issubset(columns))
        for columns in (None, "tenant", ["tenant"], ("tenant", "tenant"), ("Tenant",), (1,)):
            with self.assertRaises(ValueError):
                projection.key_flags(columns)
        for bad in ("", False, 0, ["A"]):
            with self.assertRaises(ValueError):
                projection.presence_flags(omission="A", unknown="B", null=bad)

    def test_witnesses(self):
        examples = projection.demonstrate()["examples"]
        for example in examples:
            if "pair" in example:
                pair = example["pair"]
                left, right = pair["source"]
                self.assertNotEqual(left["tenant"], right["tenant"])
                self.assertEqual(left["local"], right["local"])
                self.assertEqual(pair["projected"], [
                    [row[name] for name in example["columns"]] for row in pair["source"]
                ])
                self.assertEqual(pair["collide"], "tenant" not in example["columns"])
        lost, missing, shared, separate = examples[3:7]
        self.assertIs(lost["result"]["value"], False)
        self.assertEqual(lost["known_states"]["ambiguous"], {"absent": ["omission", "unknown"]})
        self.assertEqual(missing["if_null_allowed"]["missing"], ["null"])
        self.assertTrue(shared["known_states"]["recoverable"])
        self.assertFalse(shared["if_null_allowed"]["recoverable"])
        self.assertEqual(shared["if_null_allowed"]["ambiguous"], {"absent": ["omission", "null"]})
        self.assertTrue(separate["if_null_allowed"]["recoverable"])
        self.assertIsNone(examples[-2]["result"]["value"])
        self.assertIs(examples[-1]["result"]["value"], True)
        self.assertEqual(examples[-1]["result"]["status"], "conflicting")

    def test_replay_and_reader_pins(self):
        examples = projection.demonstrate()
        self.assertTrue(examples["synthetic"])
        self.assertFalse(examples["published"])
        self.assertEqual(len(examples["examples"]), 14)
        for row in examples["examples"]:
            answer = projection.fixture(row["operation"]).run(row["operation"], **row["inputs"])
            self.assertEqual(answer, row["result"])
            self.assertIsNone(answer["identity"]["approval"])
        with patch.object(projection, "VERSION", "different"):
            with self.assertRaises(ValueError):
                projection.demonstrate()
        for op in projection.PINS:
            with patch.dict(projection.PINS, {op: "0" * 64}):
                with self.assertRaises(ValueError):
                    projection.demonstrate()
