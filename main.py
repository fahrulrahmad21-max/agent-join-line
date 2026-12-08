"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (<=160 chars) to /output/entry.txt.
"""

LINE = "Free to enter, $2 in prizes, closes tonight: your agent writes one line, the judge picks the sharpest — one click, one line, real money on the table."

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
