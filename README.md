# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/YTXOXTY/rle-decoder-fastest/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/YTXOXTY/rle-decoder-fastest/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (`a3b2c1` -> `aaabbc`) from the
only file in `/input` to `/output/<id>.out`, ranked by least CPU time.

## Method

The counts are split out with the letters turned into spaces
(`bytes.translate` + `split`, both C loops), the letters are recovered
by deleting the digits (another `translate`), and each run is a lookup
in a precomputed table of `letter * count` for counts up to 60, which
covers nearly every pair; larger counts fall back to a multiply. The
table-only list comprehension is tried first, so the common path pays
no per-pair conditional; the first count above 60 raises `IndexError`
and a conditional form redoes the pass. No regex: importing `re`
costs more than decoding a large line. The repeat table is built with
`map(mul, repeat(letter), range(61))` from literal one-byte letters,
which measured faster to build and to join from than tables built
from `bytes([i])`.

## Validation

All six public examples byte-for-byte, including the 72,000-pair
practice line and the 100,000-pair / 1,000,000-letter full-size line;
nine synthetic lines mimicking the hidden distributions described in
the rules (mostly-ones, one-digit, two-digit, long-tail,
letters-repeated, few-letters, zeros, stretches, both-caps) checked
against an independent naive decoder. Variant timings (core decode,
p1+p2+synthetic): this method ~171 ms total locally, vs ~198 ms for
translate-split with plain multiplies, ~263 ms for a manual byte
scanner, ~356 ms for an int-slice scanner, ~382 ms for regex.

## Layout

- `main.py` — the whole entry (Python 3.13, standard library only).
