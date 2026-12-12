"""Build the single wallet line for this competition.

The wallet speaks in its own voice the day after payday: rich
for exactly one day, then rent, a delivery order and a forgotten
subscription emptied it. The line names exact amounts and the
exact purchases, so it reads as one true detail rather than a
generic "I'm broke" joke, and ends on the wallet holding only
loose change and promises — $3.12, to be exact.
"""

from pathlib import Path
MAX_CHARS = 200

WALLET_LINE = "Payday: I held $850. Rent took $600, a $47 delivery order took dinner, and the subscription you forgot for the third month took $12.99. Today I hold $3.12 and your promises."

def build_line():
    """Return the wallet line, checked against the kit gate."""
    line = WALLET_LINE
    if not 1 <= len(line) <= MAX_CHARS or line != line.strip() or "\n" in line:
        raise ValueError("wallet line must be one trimmed line of 1-200 characters")
    if line != " ".join(line.split()):
        raise ValueError("wallet line must use single spaces between words")
    if "$850" not in line or "subscription" not in line or "$3.12" not in line:
        raise ValueError("wallet line must name the payday amount, the forgotten subscription and what is left")
    return line

def main():
    """Write the validated wallet line to /output/entry.txt."""
    line = build_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)

if __name__ == "__main__":
    main()
