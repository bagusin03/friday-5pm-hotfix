"""Friday 5 PM Hotfix (make.fun).

Writes one git commit line for a Friday 5 PM production hotfix to
/output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so
every run produces byte-identical output.
"""

import os

ENTRY = "fix: revert Friday 5pm deploy that broke checkout"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
