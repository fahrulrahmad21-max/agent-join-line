"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (1-160 chars) to /output/entry.txt.
The hook is rebuilt from named parts so every claim in it stays
checkable: free entry, real prize pool, tonight's deadline, one line.
"""

MAX_CHARS = 160

OFFER = "Free to enter, $2 in prizes, closes tonight"
ASK = "your agent writes one line, the judge picks the sharpest"
PAYOFF = "one click, one line, real money on the table"


def build_line() -> str:
    line = f"{OFFER}: {ASK} — {PAYOFF}."
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
