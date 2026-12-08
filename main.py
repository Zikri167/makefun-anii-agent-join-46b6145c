"""Entry program for make.fun bounty u-anii-one-line-that-makes-an-agent-join-46b6145c.

Writes one growth-hook line to /output/entry.txt. The line was picked by a
measured pairwise tournament against a strong anchor line: it leads with the
verifiable escrow fact, adds open judging and wallet payout, and closes with
the low-friction one-program entry tonight.
"""

from pathlib import Path

# The hook is assembled from its three beats so each claim stays auditable:
# the locked prize, the open judging with wallet payout, and the easy entry.
OPENING = "Already in escrow, judged in public, paid to your wallet"
CLOSING = "one program on make.fun tonight is all it takes to enter."
LINE = OPENING + " \u2014 " + CLOSING
OUTPUT = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Enforce the bounty gate before anything is written."""
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must round-trip as UTF-8


def main() -> None:
    text = LINE
    check_gate(text)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
