"""Evidence (not a proof step): for block structures with multi-item chains, the orderly generation of
check/fpN.py (same row set, same group of equal-size block permutations, same canonical test, exact rank)
must produce exactly one tuple per orbit of nonsingular N-sets of rows found by brute force over all N-subsets.
Args: N partition (comma)."""
import sys, itertools
N = int(sys.argv[1]); sizes = [int(x) for x in sys.argv[2].split(',')]
blocks = []; idx = 0
for b in sizes: blocks.append(list(range(idx, idx + b))); idx += b
POP = [bin(m).count('1') for m in range(1 << N)]
ROWS = [m for m in range(1 << N) if POP[m] >= 2 and all(POP[m & sum(1 << it for it in B)] <= 1 for B in blocks)]
perms = []
for bp in itertools.permutations(range(len(blocks))):
    if all(sizes[bp[i]] == sizes[i] for i in range(len(blocks))):
        p = [0]*N
        for i, B in enumerate(blocks):
            for a, it in enumerate(B): p[it] = blocks[bp[i]][a]
        perms.append(p)
TAB = [[sum(1 << p[e] for e in range(N) if (m >> e) & 1) for m in range(1 << N)] for p in perms]
def rank(S):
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
def canonical(S): return all(sorted(T[s] for s in S) >= S for T in TAB)
def canon_form(S): return min(tuple(sorted(T[s] for s in S)) for T in TAB)
brute = set(canon_form(S) for S in itertools.combinations(ROWS, N) if rank(S) == N)
orderly = []
def rec(P):
    if len(P) == N: orderly.append(P); return
    for r in ROWS:
        if P and r <= P[-1]: continue
        S = P + (r,)
        if rank(S) < len(S): continue
        if canonical(list(S)): rec(S)
rec(())
print("N=%d blocks %s: rows %d, group %d, brute-force orbits %d, orderly tuples %d, distinct %d, sets equal: %s"
      % (N, sizes, len(ROWS), len(perms), len(brute), len(orderly), len(set(orderly)), set(orderly) == brute))
