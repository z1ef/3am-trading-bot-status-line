#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line — make.fun entry.

Writes one status line to /output/entry.txt as UTF-8 with no trailing
newline, after checking it against the competition gate (1-140
characters, not only whitespace), then reads the file back and verifies
the bytes match exactly. Standard library only; no network, no stdin.

Candidates drafted (different voices):
- deadpan log: "03:00 status: bought the dip 14 times, down $212;
  the dip has filed for custody of the account."
- confession: "3 AM update: I panic-sold the bottom, bought back
  higher, and called it risk management in the group chat."
- status-page parody: "All systems operational except the portfolio:
  41 trades tonight, -$163, now apologizing to the candlesticks."
- escalation + witness: the line below — exact time, trade count,
  PnL, two liquidations, and the cat as third-party witness, ending
  on a short kicker. Picked as the strongest.
"""

from pathlib import Path

ENTRY = (
    "3:07 AM: 23 trades, down $148, liquidated twice by 2:41. "
    "The cat is watching the chart like she could do better. "
    "Honestly? She might."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text: str) -> bytes:
    """Return the UTF-8 payload if text passes the 1-140 char gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(text)} outside gate 1-140")
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text.encode("utf-8")


def main() -> None:
    text = ENTRY
    payload = check_gate(text)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)

    written = OUTPUT_PATH.read_bytes()
    if written != payload:
        raise SystemExit("read-back mismatch: entry.txt bytes differ")
    if written.endswith(b"\n") or written.decode("utf-8") != text:
        raise SystemExit("read-back mismatch: entry.txt is not the exact line")


if __name__ == "__main__":
    main()
