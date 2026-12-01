"""Funniest One-Line Programmer Horoscope — entry writer.

Writes the horoscope line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). The competition gate is 1 to 159 UTF-8 characters,
not only whitespace, in a single line.
"""

import os

ENTRY = (
    "Virgo, Saturn enters your house of deploys this week, and the "
    "rollback you rehearsed in staging will finally get its opening night."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-159")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
