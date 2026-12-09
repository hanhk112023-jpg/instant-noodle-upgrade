#!/usr/bin/env python3
"""One instant noodle pack, one genius upgrade.

Deterministic, no network: prints the entry line and writes it to
/output/entry.txt (overridable via the ENTRY_OUTPUT environment variable).
"""

import os

ENTRY = (
    "Spoon chili crisp over the hot, just-drained noodles and toss until "
    "every strand glistens, crackling with garlic, sesame, and slow heat."
)
MAX_CHARS = 180


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(output)
        if parent:
            os.makedirs(parent, exist_ok=True)
            try:
                os.chmod(parent, 0o755)
            except OSError:
                pass
        with open(output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        try:
            os.chmod(output, 0o644)
        except OSError:
            pass
    except OSError:
        pass
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
