"""Small Refactor, 214 Files, One Line — entry writer.

Writes the single-line commit message to $MAKEFUN_OUTPUT_DIR/entry.txt
(the grader mounts that directory at /output).
"""

import os

ENTRY = (
    "refactor: renamed one variable. 214 files changed; "
    "the reviewer approved in 12 seconds \u2014 "
    "nobody reads a diff that big."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only whitespace, on a single line.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 character gate"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
