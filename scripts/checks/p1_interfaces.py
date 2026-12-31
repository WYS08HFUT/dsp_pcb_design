"""Cross-check OSFP external contacts and selected OIF reference values.

No board, netlist, vendor data or channel measurement is read or written.
"""
import argparse
import csv
import hashlib
import re
import subprocess
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MSA = "c8e80dda50e85b1d4ec96c88642d8a9ed0ed254124f9442f20c51559533850eb"
OIF = "4a5b04454048ab490d5affaaafef221991c2856cb6b75d9e9f078eee28eb3f21"
HEADER = ["contact", "side", "signal", "module_direction", "mate_order"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def figure_contacts():
    """Figure 15-1 read top-to-bottom on each face, with module-relative I/O."""
    bottom = """GND TX2p TX2n GND TX4p TX4n GND TX6p TX6n GND TX8p TX8n GND
                SCL VCC VCC LPWn/PRSn GND RX7n RX7p GND RX5n RX5p GND RX3n
                RX3p GND RX1n RX1p GND""".split()
    top = """GND TX1p TX1n GND TX3p TX3n GND TX5p TX5n GND TX7p TX7n GND
             SDA VCC VCC INT/RSTn GND RX8n RX8p GND RX6n RX6p GND RX4n RX4p
             GND RX2n RX2p GND""".split()
    require(len(bottom) == len(top) == 30, "contact count in figure")
    category = {"GND": ("return", "1"), "VCC": ("power_in", "2"),
                "TX": ("in", "3"), "RX": ("out", "3")}
    for pin, signal in enumerate(bottom + top[::-1], 1):
        key = signal[:2] if signal.startswith(("TX", "RX")) else signal
        direction, order = category.get(key, ("bidir", "3"))
        yield [str(pin), "bottom" if pin <= 30 else "top", signal, direction, order]


def check_contacts(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        require(next(reader, None) == HEADER, "unexpected CSV header")
        rows = list(reader)
    require(len(rows) == 60, f"expected 60 contacts, read {len(rows)}")
    for expected, actual in zip(figure_contacts(), rows):
        require(actual == expected, f"contact {expected[0]} expected {expected}, read {actual}")
    return rows


def verify_pdf(path, expected):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    require(digest == expected, f"recheck source revision for {path.name} ({digest})")
    print(f"{path.name} SHA-256 {digest}")


def check_table(path, rows):
    # Poppler puts the notes on adjacent lines in this revision. Fail closed
    # if its column layout changes or a direction is missing.
    directions = {"Input from Host": "in", "Output to Host": "out",
                  "Power from Host": "power_in", "Bi-directional": "bidir",
                  "Ground": "return"}
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "160", "-l", "161", str(path), "-"],
        encoding="utf-8")
    table = []
    for line in text.splitlines():
        fields = line.split()
        if len(fields) < 4 or not fields[0].isdigit():
            continue
        direction = " ".join(fields[-4:-1]) if fields[-2] == "Host" else fields[-2]
        require(direction in directions, f"unexpected direction on pin {fields[0]}: {direction}")
        table.append((fields[0], fields[1], directions[direction], fields[-1]))
    require(table == [(r[0], r[2], r[3], r[4]) for r in rows],
            "Table 15-2 mismatch or extraction error")
    print(f"Table 15-2 (pp.160-161) matched {len(table)} numbers, signals, directions and mating orders")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contacts", type=Path, default=ROOT / "docs/osfp_contacts.csv")
    parser.add_argument("--msa", type=Path, help="OSFP Rev 5.22 PDF, needs pdftotext")
    parser.add_argument("--oif", type=Path, help="OIF-CEI-06.0 PDF for revision verification")
    args = parser.parse_args()
    rows = check_contacts(args.contacts)
    print("Figure 15-1 and Tables 15-1/2 transcription:", len(rows), "contacts",
          dict(Counter(r[3] for r in rows)))
    if args.msa:
        verify_pdf(args.msa, MSA)
        check_table(args.msa, rows)
    else:
        print("MSA PDF comparison skipped")
    if args.oif:
        verify_pdf(args.oif, OIF)
    else:
        print("OIF PDF hash check skipped")

    fb = D("53.125")  # OSFP Rev 5.22 section 15.4, 800GAUI-8
    f = fb / 2
    print(f"PAM4: {fb} GBd, {fb * 2} Gb/s per lane, Nyquist {f} GHz")
    # At the breakpoint, equations 25-1/2 use their lower-frequency branches.
    print(f"OIF 25-1 SCD11 < {-22 + 14*f/fb} dB, 25-2 SDC22 < {-25 + 20*f/fb} dB")
    print(f"OIF Tables 25-1/4 SCC22 <= {-D('1.6') - D('0.1')*f} dB")
    print(f"OIF upper frequency min(0.8*fb,43 GHz) = {min(D('0.8')*fb, D(43))} GHz")
    print("Scope: external interface cross-check only. No P1 release or channel test.")


if __name__ == "__main__":
    main()
