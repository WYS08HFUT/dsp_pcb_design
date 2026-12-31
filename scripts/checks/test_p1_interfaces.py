"""Offline regression tests for the external interface review."""
import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import p1_interfaces as interface


class ContactTests(unittest.TestCase):
    def setUp(self):
        self.rows = interface.check_contacts(interface.ROOT / "docs/osfp_contacts.csv")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "contacts.csv"

    def assert_invalid(self, message):
        with self.path.open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(interface.HEADER)
            writer.writerows(self.rows)
        with self.assertRaisesRegex(ValueError, message):
            interface.check_contacts(self.path)

    def test_missing_contact(self):
        self.rows.pop()
        self.assert_invalid("expected 60")

    def test_reversed_tx_pair(self):
        self.rows[1][2], self.rows[2][2] = self.rows[2][2], self.rows[1][2]
        self.assert_invalid("contact 2 ")

    def test_wrong_face(self):
        self.rows[30][1] = "bottom"
        self.assert_invalid("contact 31 ")

    def test_wrong_mating_order(self):
        self.rows[44][4] = "3"
        self.assert_invalid("contact 45 ")

    def test_pdf_revision_change(self):
        self.path.write_bytes(b"unexpected revision")
        with self.assertRaisesRegex(ValueError, "recheck source revision"):
            interface.verify_pdf(self.path, interface.MSA)

    @patch.object(interface.subprocess, "check_output")
    def test_lost_pdf_columns(self, extract):
        extract.return_value = "1 GND Ground 1\n2 TX2p Transmitter Data 3\n"
        with self.assertRaisesRegex(ValueError, "unexpected direction on pin 2"):
            interface.check_table(self.path, self.rows)

    @patch.object(interface.subprocess, "check_output")
    def test_truncated_pdf_table(self, extract):
        extract.return_value = "1 GND Ground 1\n"
        with self.assertRaisesRegex(ValueError, "Table 15-2 mismatch"):
            interface.check_table(self.path, self.rows)


if __name__ == "__main__":
    unittest.main()
