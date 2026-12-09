# CHECK.md — local test results (9 Dec 2026)

Entry: Prediction: Solana's Lowest Price in the Next 24 Hours
Slug: u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b

## Output

`/output/entry.txt` content (142 characters + trailing newline = 143 bytes):

> SOL bottoms at $57.42 in the next 24 hours: the Dec 6 rejection at
> $63 left sellers in control and $58.50 support cracks on the next
> leg down.

Gate: UTF-8 text, 1–180 characters, not only whitespace — PASS
(142 characters, one line, one exact predicted price + concrete reason).

## Tests run

1. Read-only copy, run as `nobody` from cwd `/`, twice, to the same
   output dir (`MAKEFUN_OUTPUT_DIR`): both runs exit 0, outputs
   byte-identical (`cmp` clean).
2. No-network run (`unshare -n`, as `nobody`): exit 0, output
   byte-identical to the networked runs. `main.py` imports only `os`;
   no socket/urllib/requests/http usage.
3. Determinism: fixed string, no clock, no randomness, no network.

## Kit check

Run from the kit folder:
`node cli/makefun.mjs check --repo <entry-dir> --worktree`
(see final report for the result).
