# Fastest Run-Length Decoder in Python 3.13 (make.fun bounty).
#
# Method: the counts are split out with the letters turned into spaces
# (bytes.translate + split, both C loops), the letters are recovered by
# deleting the digits (another translate), and each run is a lookup in
# a precomputed table of letter*count for counts up to 60 - which
# covers nearly every pair in the hidden distributions - falling back
# to a multiply for larger counts. The table-only list comprehension
# is tried first so the common path pays no per-pair conditional; the
# first count above 60 raises IndexError and the conditional form
# redoes the pass (hidden lines hold only a few such counts, so the
# wasted partial pass is short). No regex: importing re costs more
# than the whole decode of a large line.
#
# Reads the only file in /input, writes /output/<same id>.out.

from itertools import repeat
from operator import mul
from os import listdir

name = listdir("/input")[0]
data = open("/input/" + name, "rb").read()

SINGLE = (b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j",
          b"k", b"l", b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t",
          b"u", b"v", b"w", b"x", b"y", b"z")
REP = [list(map(mul, repeat(s), range(61))) for s in SINGLE]
TBL = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)

raw = data.translate(TBL).split()
letters = data.translate(None, b"0123456789\n")
try:
    pieces = [REP[letter - 97][n]
              for letter, n in zip(letters, map(int, raw))]
except IndexError:
    pieces = [REP[letter - 97][n] if n < 61 else SINGLE[letter - 97] * n
              for letter, n in zip(letters, map(int, raw))]

# The trailing LF rides as a join piece: one write, and no extra
# copy of the (up to 1 MB) result that result + b"\n" would make.
pieces.append(b"\n")
out = open("/output/" + name[:-3] + ".out", "wb")
out.write(b"".join(pieces))
out.close()
