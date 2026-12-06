"""First program for FP*(6, theta) on the block structure (1^6) (six singleton blocks), theta = optional 4th argument
(the default written below, delta = 23/12, theta = 11/12, is NOT the value of the proof; the proof runs it with 3/4):
EXHAUSTIVE exact check.
Instances: M = 6 distinct rows G_j (subsets of 6 items with |G_j| >= 2), nonsingular over Q, one per orbit of the
column permutation group S_6 (orderly generation: sorted row tuples, canonical = lexicographically least sorted image
under the 720 column permutations; prefixes of canonical tuples are canonical; row permutations are absorbed by sorting).
For every integer cap vector c with 1 <= c_j <= |G_j| - 1: v = M^{-1}(c - theta 1), computed exactly as
v = adj(M)(12c - 11)/(12 det M); if v in (0,1)^6, decide v in conv{L subset of [6] : |L cap G_j| <= c_j for all j}:
HiGHS proposes lambda (max relative margin t: sum lambda_L 1_L >= v + t(1 - v)), then lambda is rationalised and VERIFIED in Fractions (lambda >= 0, sum = 1, every
L allowed, sum lambda_L 1_L >= v componentwise; down-closedness of the allowed family then gives exact marginals).
Unverified instances are written out (never counted as passed).  Args: part nparts outfile."""
import sys, itertools, time
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
part, nparts, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
theta = Fr(sys.argv[4]) if len(sys.argv) > 4 else Fr(11, 12)
MASKS = [m for m in range(64) if bin(m).count('1') >= 2]
PERMS = list(itertools.permutations(range(6)))
TAB = [[sum(1 << p[e] for e in range(6) if (m >> e) & 1) for m in range(64)] for p in PERMS]
POP = [bin(m).count('1') for m in range(64)]
def canonical(S):
    for T in TAB:
        img = sorted(T[s] for s in S)
        if img < S: return False
    return True
def rank(S):
    # exact rank over the rationals of the 0/1 rows S (bitmasks over 6 columns); fraction-free integer elimination
    rows = [[(s >> e) & 1 for e in range(6)] for s in S]; r = 0
    for col in range(6):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                a, b = rows[r][col], rows[i][col]; rows[i] = [a*x - b*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
def det_adj(S):
    A = [[(s >> e) & 1 for e in range(6)] for s in S]   # row j = G_j
    # exact inverse via Fractions Gauss-Jordan
    n = 6; B = [[Fr(A[i][j]) for j in range(n)] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    det = Fr(1)
    for col in range(n):
        piv = next(r for r in range(col, n) if B[r][col] != 0)
        if piv != col: B[col], B[piv] = B[piv], B[col]; det = -det
        det *= B[col][col]; pv = B[col][col]; B[col] = [x / pv for x in B[col]]
        for r in range(n):
            if r != col and B[r][col] != 0:
                f = B[r][col]; B[r] = [a - f*b for a, b in zip(B[r], B[col])]
    inv = [row[n:] for row in B]           # inv[e][j]
    return det, inv
ALL = list(range(64))
def member(v, S, caps):
    Ls = [L for L in ALL if all(POP[L & G] <= c for G, c in zip(S, caps))]
    nL = len(Ls); X = np.array([[(L >> e) & 1 for L in Ls] for e in range(6)], float)
    cobj = np.zeros(nL + 1); cobj[-1] = -1
    r = linprog(cobj, A_ub=np.hstack([-X, np.array([[1 - float(x)] for x in v])]), b_ub=-np.array([float(x) for x in v]),
                A_eq=np.hstack([np.ones((1, nL)), np.zeros((1, 1))]), b_eq=[1], bounds=[(0, None)]*nL + [(None, 1)], method='highs')
    if r.status != 0: return None, None
    lam = [Fr(max(x, 0.0)).limit_denominator(10**9) for x in r.x[:nL]]
    s = sum(lam)
    if s == 0: return r.x[-1], False
    lam = [x / s for x in lam]
    ok = all(sum(lam[i] for i, L in enumerate(Ls) if (L >> e) & 1) >= v[e] for e in range(6))
    return r.x[-1], ok
# level-by-level orderly generation up to level 3 (shared), then split
level = [()]
for k in range(3):
    nxt = []
    for P in level:
        lo = P[-1] if P else -1
        for m in MASKS:
            if m <= lo: continue
            S = P + (m,)
            if rank(S) < len(S): continue
            if canonical(list(S)): nxt.append(S)
    level = nxt
mine = [P for i, P in enumerate(level) if i % nparts == part]
t0 = time.time(); stats = dict(prefix3=len(level), mine=len(mine), M6=0, pairs=0, valid=0, passed=0, unverified=0)
minmargin = 9; argmin = None
out = open(outf, 'w')
def rec(P):
    global minmargin, argmin
    if len(P) == 6:
        stats['M6'] += 1
        det, inv = det_adj(P)
        ranges = [range(1, POP[G]) for G in P]
        for c in itertools.product(*ranges):
            stats['pairs'] += 1
            v = [sum(inv[e][j] * (c[j] - theta) for j in range(6)) for e in range(6)]
            if not all(0 < x < 1 for x in v): continue
            stats['valid'] += 1
            m, ok = member(v, P, c)
            if ok: stats['passed'] += 1
            else:
                stats['unverified'] += 1; out.write("UNVERIFIED %s %s %s %s\n" % (P, c, [str(x) for x in v], m)); out.flush()
            if m is not None and m < minmargin: minmargin, argmin = m, (P, c, [str(x) for x in v])
        return
    for m in MASKS:
        if m <= P[-1]: continue
        S = P + (m,)
        if rank(S) < len(S): continue
        if canonical(list(S)): rec(S)
for i, P in enumerate(mine):
    rec(P)
    out.write("PROGRESS prefix %d/%d %s stats %s minmargin %.5f elapsed %.0f\n" % (i + 1, len(mine), P, stats, minmargin, time.time() - t0)); out.flush()
out.write("DONE part %d/%d stats %s least margin %.6f at %s elapsed %.0f\n" % (part, nparts, stats, minmargin, argmin, time.time() - t0))
out.close()
