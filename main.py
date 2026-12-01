"""Last Words at 1 Percent — entry program.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt (and to stdout). Deterministic, no network,
no input, no dependencies beyond Python 3.
"""

import os

LINE = "I carried 847 photos of your ex so you wouldn't have to. You're welcome. Goodbye."


def validate(text):
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    return text


def main():
    line = validate(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        # /output may not exist in a local run; stdout still carries the line.
        pass
    print(line, end="")


if __name__ == "__main__":
    main()
