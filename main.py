"""Friday 5 PM Hotfix (make.fun).

Writes one git commit line for a Friday 5 PM production hotfix to
/output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so
every run produces byte-identical output.
"""

import os

ENTRY = "fix: revert Friday 5pm deploy that broke checkout"

OUTPUT_PATH = "/output/entry.txt"

# Competition gate (RULES): entry.txt must be UTF-8 text of 1-100
# characters, a single line, and not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 100


def main() -> None:
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, "ENTRY out of 1-100 char gate"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be one line"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
