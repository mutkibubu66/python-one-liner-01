"""Best One Line of Python — make.fun entry.

Writes a single Python one-liner (a quine) to entry.txt.
The line, when run as written, prints exactly itself.
"""

import hashlib
import os

ONE_LINER = "s='s=%r;print(s%%s)';print(s%s)"

# Verified 2026-12-06: the line runs as written under python3 and prints
# exactly itself (31 chars, no extra output). entry.txt sha256 over 3 runs:
# 2bf977a65f705d7020948bc808d2323f3e5f60adbca43f0008a36f788c627f04


def validate(content: str) -> None:
    """The entry must be exactly one non-empty line of Python."""
    assert content, "entry is empty"
    assert "\n" not in content.rstrip("\n"), "entry must be a single line"
    assert content.count("\n") == 0, "entry must not contain a newline"
    assert content.strip() == content, "entry must have no surrounding whitespace"
    compile(content, "<entry>", "exec")  # must be valid Python as written


def main() -> None:
    validate(ONE_LINER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ONE_LINER)
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {path} ({len(ONE_LINER)} chars) sha256={digest}")


if __name__ == "__main__":
    main()
