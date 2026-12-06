"""First program for the finite problem FP*(N, theta) (delta = 1 + theta)
for N = 4, 5 or 6 pseudo-items.  Block structure = partition of N items into chains (bottom-up).  T = N distinct rows
(>= 2 items, <= 1 per block), nonsingular, one per orbit of the equal-size-block group (orderly generation as in
fp6tl_th.py).  For every integer c with 1 <= c_j <= |G_j| - 1: x = M^{-1}(c - theta) exactly; kept iff 0 < x < 1 and strictly
increasing in blocks.  N = 6: decide x in conv{top-segment L : |L cap G_j| <= c_j}.  N < 6: additionally every choice of 6 - N
extra rows E (with repetition) (admissible, >= 2 items) with its least cap ceil(x(E) + theta) (skipped if that cap >= |E|) -- 6 rows in
all, as in the induction of PROOF.md Lemma 4.4.  Membership: HiGHS max relative margin, lambda rationalised and
VERIFIED in Fractions; failures/unverified written out.  Args: N partition(comma) theta outfile."""
import sys, itertools, time, math
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
N = int(sys.argv[1]); sizes = [int(x) for x in sys.argv[2].split(',')]; th = Fr(sys.argv[3]); outf = sys.argv[4]
blocks = []; idx = 0
for b in sizes: blocks.append(list(range(idx, idx + b))); idx += b
assert idx == N
FULL = 1 << N
POP = [bin(m).count('1') for m in range(FULL)]
ROWS = [m for m in range(FULL) if POP[m] >= 2 and all(POP[m & sum(1 << it for it in B)] <= 1 for B in blocks)]
perms = []
for bp in itertools.permutations(range(len(blocks))):
    if all(sizes[bp[i]] == sizes[i] for i in range(len(blocks))):
        p = [0]*N
        for i, B in enumerate(blocks):
            for a, it in enumerate(B): p[it] = blocks[bp[i]][a]
        perms.append(p)
TAB = [[sum(1 << p[e] for e in range(N) if (m >> e) & 1) for m in range(FULL)] for p in perms]
def canonical(S):
    for T in TAB:
        if sorted(T[s] for s in S) < S: return False
    return True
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
def inverse(S):
    n = N; B = [[Fr((S[i] >> j) & 1) for j in range(n)] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if B[r][col] != 0)
        B[col], B[piv] = B[piv], B[col]; pv = B[col][col]; B[col] = [x / pv for x in B[col]]
        for r in range(n):
            if r != col and B[r][col] != 0:
                f = B[r][col]; B[r] = [a - f*b for a, b in zip(B[r], B[col])]
    return [row[n:] for row in B]
LOST = []
for segs in itertools.product(*[range(len(B) + 1) for B in blocks]):
    L = 0
    for B, s in zip(blocks, segs):
        for it in B[len(B) - s:]: L |= 1 << it
    LOST.append(L)
def member(v, rows, caps):
    Ls = [L for L in LOST if all(POP[L & G] <= c for G, c in zip(rows, caps))]
    nL = len(Ls); X = np.array([[(L >> e) & 1 for L in Ls] for e in range(N)], float)
    cobj = np.zeros(nL + 1); cobj[-1] = -1
    r = linprog(cobj, A_ub=np.hstack([-X, np.array([[1 - float(x)] for x in v])]), b_ub=-np.array([float(x) for x in v]),
                A_eq=np.hstack([np.ones((1, nL)), np.zeros((1, 1))]), b_eq=[1], bounds=[(0, None)]*nL + [(None, 1)], method='highs')
    if r.status != 0: return None, False
    lam = [Fr(max(x, 0.0)).limit_denominator(10**9) for x in r.x[:nL]]
    s = sum(lam)
    if s == 0: return r.x[-1], False
    lam = [x / s for x in lam]
    return r.x[-1], all(sum(lam[i] for i, L in enumerate(Ls) if (L >> e) & 1) >= v[e] for e in range(N))
t0 = time.time(); st = dict(rows=len(ROWS), group=len(perms), MT=0, pairs=0, valid=0, checks=0, passed=0, bad=0)
minm = 9; argm = None; out = open(outf, 'w')
def handle(P, c, v):
    global minm, argm
    act = []
    for E in ROWS:
        cap = math.ceil(sum(v[e] for e in range(N) if (E >> e) & 1) + th)
        if cap < POP[E]: act.append((E, cap))
    tests = [([], [])] if (6 - N == 0 or not act) else [([a[0] for a in comb], [a[1] for a in comb]) for comb in itertools.combinations_with_replacement(act, 6 - N)]
    for ex, cx in tests:
        st['checks'] += 1
        m, ok = member(v, list(P) + ex, list(c) + cx)
        if ok: st['passed'] += 1
        else: st['bad'] += 1; out.write("BAD %s %s extra %s %s %s %s\n" % (P, c, ex, cx, [str(x) for x in v], m)); out.flush()
        if m is not None and m < minm: minm, argm = m, (P, c, ex, cx, [str(x) for x in v])
def rec(P):
    if len(P) == N:
        st['MT'] += 1; inv = inverse(P)
        for c in itertools.product(*[range(1, POP[G]) for G in P]):
            st['pairs'] += 1
            v = [sum(inv[e][j] * (c[j] - th) for j in range(N)) for e in range(N)]
            if not all(0 < x < 1 for x in v): continue
            if any(not (v[B[a]] < v[B[a+1]]) for B in blocks for a in range(len(B) - 1)): continue
            st['valid'] += 1; handle(P, c, v)
        return
    for r in ROWS:
        if P and r <= P[-1]: continue
        S = P + (r,)
        if rank(S) < len(S): continue
        if canonical(list(S)):
            rec(S)
            if len(S) == 2: out.write("PROGRESS %s %s minmargin %.5f elapsed %.0f\n" % (S, st, minm, time.time() - t0)); out.flush()
rec(())
out.write("DONE N=%d blocks %s theta %s stats %s least margin %.6f at %s elapsed %.0f\n" % (N, sizes, th, st, minm, argm, time.time() - t0)); out.close()
