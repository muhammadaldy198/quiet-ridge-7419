# SPDX-License-Identifier: MIT
"""Gate test: run main.py, assert /output/entry.txt is the survivor line."""

import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent
EXPECTED = "By end-2027, 60% chance most AI agents settle API bills in USDT on Lightning while quoting customers in dollars, because invoices are dollar-denominated even when the rails are Bitcoin's."


def test_entry_gate() -> None:
    subprocess.run([sys.executable, str(REPO / "main.py")], check=True)
    text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    assert line == EXPECTED, "survivor text changed"
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert text.count("\n") == 1 and text.endswith("\n")
    assert "2027" in line and "AI agents" in line and "Bitcoin" in line
    assert "most" in line and "USDT on Lightning" in line and "because" in line
    assert len(line.split()) >= 25
    assert "dollar-denominated" in line and "60%" in line and "because" in line
    assert "March 21" not in line and "Coinbase" not in line and "x402" not in line
    print(f"PASS gate: {len(line)} chars, one line")
    print(line)


if __name__ == "__main__":
    test_entry_gate()
