"""Exact check of the lower-bound objects for PS-W(6, delta) (Remark after Corollary 4.7 of PROOF.md; not a proof step).
Object O_n (n = 4, 5, 6): n two-level blocks, every loss probability equal to x, cut sets = the n subsets of size n-1
(n <= 6 cut sets), plus for n = 4 the K4 variant (six pairs).  Caps floor(x(G) + delta).  Certificate of failure:
a = all-ones, max_{allowed L} |L| < E|Lambda| = n x.  Prints, for each object, the threshold delta below which some x fails."""
from fractions import Fraction as Fr
from itertools import combinations
import math
def check(n, rows, x, delta):
    caps = [math.floor(len(G)*x + delta) for G in rows]
    best = max(len(L) for r in range(n+1) for L in combinations(range(n), r)
               if all(len(set(L) & set(G)) <= c for G, c in zip(rows, caps)))
    return best, n*x, best < n*x
for name, n, rows, thr in [("K4 pairs", 4, list(combinations(range(4), 2)), Fr(3, 2)),
                           ("O4 3-subsets", 4, list(combinations(range(4), 3)), Fr(3, 2)),
                           ("O5 4-subsets", 5, list(combinations(range(5), 4)), Fr(8, 5)),
                           ("O6 5-subsets", 6, list(combinations(range(6), 5)), Fr(5, 3))]:
    s = len(rows[0])
    for delta in (thr - Fr(1, 100), thr, Fr(7, 4), Fr(23, 12)):
        # choose x just below the cap jump: s x + delta < floor(s x + delta) + 1, maximise x with cap = s-1 (pairs: cap 1)
        capt = s - 1
        xmax = (capt + 1 - delta) / s          # cap = capt iff s x + delta < capt + 1
        x = xmax - Fr(1, 10**6)
        if not (0 < x < 1): print(name, "delta", delta, "x out of range"); continue
        best, mean, fail = check(n, rows, x, delta)
        print("%s: delta=%s x=%s: max allowed |L| = %d, E|Lambda| = %s, PS-W fails here: %s" % (name, delta, x, best, mean, fail))
