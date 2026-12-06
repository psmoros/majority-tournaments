"""Self-check of the orderly generation used in fp6tl_th.py / fpN.py on smaller sizes (N = 4, 5 items,
N rows with >= 2 items, nonsingular): the set of canonical tuples produced by orderly generation must equal the set
of least sorted images of ALL nonsingular row sets (brute force over all combinations).  Same canonical/rank code."""
import itertools
import numpy as np
for N in (4, 5):
    ROWS = [m for m in range(1 << N) if bin(m).count('1') >= 2]
    TAB = [[sum(1 << p[e] for e in range(N) if (m >> e) & 1) for m in range(1 << N)] for p in itertools.permutations(range(N))]
    def rank(S):
        # exact rank over the rationals of the 0/1 rows S (bitmasks over N columns); fraction-free integer elimination
        rows = [[(s >> e) & 1 for e in range(N)] for s in S]; r = 0
        for col in range(N):
            piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
            if piv is None: continue
            rows[r], rows[piv] = rows[piv], rows[r]
            for i in range(len(rows)):
                if i != r and rows[i][col] != 0:
                    a, b = rows[r][col], rows[i][col]; rows[i] = [a*x - b*y for x, y in zip(rows[i], rows[r])]
            r += 1
        return r
    def canon_form(S): return min(tuple(sorted(T[s] for s in S)) for T in TAB)
    def canonical(S): return all(sorted(T[s] for s in S) >= S for T in TAB)
    brute = set()
    for S in itertools.combinations(ROWS, N):
        if rank(S) == N: brute.add(canon_form(S))
    orderly = []
    def rec(P):
        if len(P) == N: orderly.append(P); return
        for r in ROWS:
            if P and r <= P[-1]: continue
            S = P + (r,)
            if rank(S) < len(S): continue
            if canonical(list(S)): rec(S)
    rec(())
    print("N=%d: brute-force orbits %d, orderly tuples %d, distinct %d, sets equal: %s" % (N, len(brute), len(orderly), len(set(orderly)), set(orderly) == brute))
