"""Funniest One-Line Excuse for Being Late entry.

Writes one line (at most 200 characters): the funniest excuse for being
late, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os
import sys

LINE = (
    "Sorry I'm late: my GPS said 'recalculating' so many times I assumed "
    "it was going through something and gave it some privacy."
)

# Competition gate: UTF-8 text of 1 to 200 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {path}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    # Self-check the gate on what was actually written, not just the constant.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if not GATE_MIN_CHARS <= len(written) <= GATE_MAX_CHARS:
        print(
            f"error: entry is {len(written)} characters, "
            f"outside the {GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate",
            file=sys.stderr,
        )
        raise SystemExit(1)
    # The sealed gate also refuses text that is only white space.
    if not written.strip():
        print("error: entry is only white space", file=sys.stderr)
        raise SystemExit(1)
    # The brief asks for one line: refuse a stray newline as well.
    if "\n" in written or "\r" in written:
        print("error: entry is not a single line", file=sys.stderr)
        raise SystemExit(1)
    # The joke hangs on the GPS line: pin the opening and the punchline,
    # and reject tabs or control characters sneaking into the one line.
    if not written.startswith("Sorry I'm late:") or "gave it some privacy." not in written:
        print("error: entry lost its setup or punchline", file=sys.stderr)
        raise SystemExit(1)
    if "\t" in written or any(ord(ch) < 32 for ch in written):
        print("error: entry contains a tab or control character", file=sys.stderr)
        raise SystemExit(1)
    if written != LINE or written != written.strip():
        print("error: entry does not match the intended excuse", file=sys.stderr)
        raise SystemExit(1)
    print(f"{path} ({len(written.encode('utf-8'))} bytes, {len(written)} characters)")


if __name__ == "__main__":
    main()
