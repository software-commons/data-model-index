"""The citation checker uses original bytes and a fixed set of research bindings."""

from hashlib import sha256
import unittest
from unittest.mock import patch

from tools import check_station_citations as check


def span(first, last, start, stop, data):
    digest = sha256(data[start:stop]).hexdigest()
    return f"L{first}-L{last} [{start},{stop}) SHA-256 {digest}."


class Citations(unittest.TestCase):
    def test_byte_ranges(self):
        data = "\nÅ\r\n終\nx".encode()
        first = span(2, 2, 1, 5, data)
        last = span(3, 4, 5, 10, data)
        locator = check.HEADER + first + " " + last
        self.assertEqual(check.check_locator(data, locator), 2)
        self.assertEqual(check.check_locator(data, check.HEADER + last), 1)
        for bad in (
            locator[1:], locator[:-1], locator + " extra",
            locator.replace("L2", "L0"), locator.replace("L4", "L5"),
            locator.replace("L3-L4", "L4-L3"), locator.replace("[1,5)", "[1,4)"),
            check.HEADER + first + " " + first, check.HEADER + last + " " + first,
            check.HEADER, check.HEADER + first + "  " + last,
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check.check_locator(data, bad)
        for bad in (data.replace(b"x", b"y"), data[:5], data.replace(b"\r\n", b"\n")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check.check_locator(bad, locator)

    def test_five_spans_bound_to_each_claim(self):
        data = b"0\n1\n2\n3\n4\n"
        source = check.SOURCES["2.3"]
        locator = check.HEADER + " ".join(
            span(i + 1, i + 1, 2 * i, 2 * i + 2, data) for i in range(5)
        )
        change = {}

        def example(kind, name):
            if kind == "source":
                return {"captured_sha256": sha256(data).hexdigest()}
            return {
                "claim": check.ref("claim", name.removesuffix("-text")),
                "basis": check.ref("source", source),
                "relation": "support",
                "citation": {"locator": locator},
                **change,
            }

        with patch.object(check, "read", side_effect=example):
            result = check.check_edition("2.3", data)
            self.assertEqual(result, {
                "gbfs-2-3-station-id-unique": 5,
                "gbfs-2-3-status-station-counterpart": 5,
            })
            with self.assertRaises(ValueError):
                check.check_edition("2.3", data + b"outside the ranges")
            with self.assertRaises(ValueError):
                check.check_edition("3.0", data)
            for change in (
                {"claim": check.ref("claim", "another")},
                {"basis": {**check.ref("source", source), "revision": 2}},
                {"relation": "context"},
                {"citation": {"locator": locator.rsplit(" L5", 1)[0]}},
            ):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    check.check_edition("2.3", data)

    def test_record_names_and_controlled_inputs(self):
        for edition, source in check.SOURCES.items():
            record = check.read("source", source)
            self.assertTrue(record["release"].startswith("v" + edition + " at "))
            with self.assertRaisesRegex(ValueError, "exact GBFS"):
                check.check_edition(edition, b"")
            for topic in check.CLAIMS:
                name = f"gbfs-{edition.replace('.', '-')}-{topic}"
                dep = check.read("dependency", name + "-text")
                claim = check.read("claim", name)
                self.assertEqual(dep["basis"], check.ref("source", source))
                self.assertEqual(dep["claim"], check.ref("claim", name))
                self.assertEqual(dep["citation"]["modality"], claim["modality"])
                self.assertEqual(dep["relation"], "support")
                self.assertEqual(dep["citation"]["locator"].count(" SHA-256 "), 5)
