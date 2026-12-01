"""Last Words at 1 Percent — one line of last words from a phone at 1% battery.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output).
Gate: 1-200 characters, no newline, no edge whitespace, not only whitespace.
"""

import os

LINE = "My last act: I deleted your 4,000 unread emails on the way out. No need to thank me \u2014 I was never going to read them either."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline or carriage return"
    assert LINE == LINE.strip(), "line must not have edge whitespace"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
