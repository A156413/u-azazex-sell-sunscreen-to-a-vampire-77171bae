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

TEXT = (
    "You survived six centuries of darkness \u2014 don\u2019t let a sunny "
    "Tuesday kill you: one dab of SPF 100 and you\u2019re at brunch by noon, "
    "ordering seconds like a mortal."
)

MAX_CHARS = 199
MIN_CHARS = 1


def main() -> None:
    if not (MIN_CHARS <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(TEXT)}"
        )
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry must be a single line")
    if not TEXT.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
