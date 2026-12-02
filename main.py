"""Write a one-line pitch to /output/entry.txt for make.fun's
'Sell Sunscreen to a Vampire' bounty.

The pitch is written in this session, after the competition
window opened, and is original to this build: a vampire who
has survived six centuries of darkness is talked out of
dying to something as ordinary as a sunny Tuesday, and one
dab of SPF 100 buys back the daylight he has been missing —
brunch by noon, ordering seconds like a mortal. No coffin,
mirror or garlic joke: the laugh comes from the gap between
six centuries of survival and one weekday.
"""

import os
import stat

TEXT = (
    "You survived six centuries of darkness \u2014 don\u2019t let a sunny "
    "Tuesday kill you: one dab of SPF 100 and you\u2019re at brunch by noon, "
    "ordering seconds like a mortal."
)

# make.fun one-line entry gate: a single line, 1-199 characters.
MAX_CHARS = 199
MIN_CHARS = 1

# Deliverable must be world-readable once written.
ENTRY_MODE = 0o644


def validate_entry(text: str) -> None:
    """Enforce the make.fun one-line gate before anything is written.

    Rejects entries that are empty, whitespace-only, too long, or
    span more than one line, so a bad pitch fails loudly here
    instead of shipping a non-compliant entry.txt.
    """
    if not text.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def verify_written(path: str, expected: str) -> None:
    """Read entry.txt back and prove it holds exactly the validated text.

    Guards against a truncated or mangled write (disk error, encoding
    slip) and against the file ending up with the wrong permissions.
    """
    with open(path, encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit(
            f"entry.txt mismatch: wrote {len(expected)} chars, "
            f"read back {len(actual)} chars"
        )
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != ENTRY_MODE:
        raise SystemExit(f"entry.txt mode {oct(mode)}, expected {oct(ENTRY_MODE)}")


def main() -> None:
    validate_entry(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, ENTRY_MODE)
    verify_written(path, TEXT)


if __name__ == "__main__":
    main()
