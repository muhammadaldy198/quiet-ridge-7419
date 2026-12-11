# SPDX-License-Identifier: MIT
"""Write the one-line 2027 Bitcoin and AI-agent forecast to /output/entry.txt."""

import pathlib

LINE = "By end-2027, 60% chance most AI agents settle API bills in USDT on Lightning while quoting customers in dollars, because invoices are dollar-denominated even when the rails are Bitcoin's."

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE
assert "2027" in LINE and "AI agents" in LINE and "Bitcoin" in LINE
assert "USDT on Lightning" in LINE and "dollar-denominated" in LINE

out = pathlib.Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
