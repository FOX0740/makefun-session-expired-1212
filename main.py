"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one original, painfully relatable expired-session notice to
/output/entry.txt, prints it, then re-reads the file and verifies it is
byte-identical to the entry and within the competition gate
(1-199 characters, not only whitespace).
"""

import os
import sys

ENTRY = (
    "Your session has expired. The website forgot who you are, deleted "
    "everything you just typed, and kept only your password \u2014 please "
    "log in again so it can forget you all over again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

    # Re-read and verify: byte-identical and within the gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written.encode("utf-8") != ENTRY.encode("utf-8"):
        print("ERROR: /output/entry.txt differs from the entry", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 199:
        print(
            f"ERROR: entry is {len(written)} characters, outside the 1-199 gate",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("ERROR: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written.rstrip("\n") or "\r" in written:
        print("ERROR: entry is not a single line", file=sys.stderr)
        return 1
    print(f"Verified: {len(written)} characters, within the 1-199 gate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
