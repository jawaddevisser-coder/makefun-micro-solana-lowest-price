"""Prediction: Solana's lowest price in the next 24 hours.

Writes one sharp, checkable prediction line to /output/entry.txt.

The call is fixed and deterministic: no network, no randomness, no
clock reads, so two runs always produce byte-identical output.
"""

import os

# One exact number, one concrete reason. SOL traded near $59.90 on
# 9 Dec 2026 after being rejected at $63 on 6 Dec, with the 7 Dec and
# 8 Dec lows at $58.94 and $58.68. The next leg down breaks the
# $58.50 shelf and stops at $57.42 before buyers step back in.
ENTRY = (
    "SOL bottoms at $57.42 in the next 24 hours: the Dec 6 rejection "
    "at $63 left sellers in control and $58.50 support cracks on the "
    "next leg down."
)


def main():
    # The gate requires 1 to 180 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise SystemExit("entry line fails the 1-180 character gate")
    if "\n" in ENTRY or ENTRY.count("$") != 3:
        raise SystemExit("entry must be one line with one exact price")
    # Collapse any accidental double spaces so every word earns its place.
    text = " ".join(ENTRY.split()) + "\n"
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(here, "entry.txt"))

    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return 0
        except OSError as exc:
            last_error = exc
    raise SystemExit("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    raise SystemExit(main())
