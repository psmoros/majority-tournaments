#!/usr/bin/env python3
"""eval_V.py: evaluate the beater cost V exactly (Python fractions, standard library only) at t points of the
4-simplex given in a text file (one point per line, 5 rationals; '#' lines skipped).

Definition: V(p_1..p_t) = min { x_1+..+x_5 : x in R^5, x >= 0, and for every j at least 3 coordinates i have
x_i >= p_{j,i} }.  Computed two ways (PROOF.md, Lemma 1.1 and Corollary 1.2):
  (1) threshold form: minimum of sum(x) over x with x_i in {0} U {p_{j,i} : j}, x feasible;
  (2) 3-set form: minimum over choices of a 3-set T_j of coordinates for every point j of
      sum_i max({0} U {p_{j,i} : i in T_j}).
Also prints: membership in the simplex, whether the configuration has no ties in any coordinate (so it realises
one order type strictly), that order type in the convention of data/orbits4.txt (labels from highest to lowest
value, strings sorted ascending, minimised over relabellings), and the majority tournament on the points
(a beats b iff a_i > b_i in at least 3 coordinates).
Usage: python3 eval_V.py POINTS_FILE [EXPECTED_VALUE]
"""
import sys, itertools
from fractions import Fraction as F

pts = []
for ln in open(sys.argv[1]):
    if ln.strip() and not ln.startswith('#'):
        pts.append([F(x) for x in ln.split()])
t = len(pts)
assert all(len(p) == 5 for p in pts)
in_simplex = all(x >= 0 for p in pts for x in p) and all(sum(p) == 1 for p in pts)
print(f't = {t} points; all in the simplex (coordinates >= 0, sum 1): {in_simplex}')

best1 = None
for x in itertools.product(*[[F(0)] + [p[i] for p in pts] for i in range(5)]):
    if all(sum(1 for i in range(5) if x[i] >= p[i]) >= 3 for p in pts):
        s = sum(x)
        if best1 is None or s < best1:
            best1 = s
best2 = None
trip = list(itertools.combinations(range(5), 3))
for T in itertools.product(trip, repeat=t):
    s = sum(max([F(0)] + [pts[j][i] for j in range(t) if i in T[j]]) for i in range(5))
    if best2 is None or s < best2:
        best2 = s
print(f'V (threshold form) = {best1}')
print(f'V (3-set form)     = {best2}')

tie_free = all(len({p[i] for p in pts}) == t for i in range(5))
print(f'no ties in any coordinate: {tie_free}')
if tie_free:
    S = [''.join(str(j) for j in sorted(range(t), key=lambda j: -pts[j][i])) for i in range(5)]
    canon = min(tuple(sorted(''.join(str(g[int(ch)]) for ch in s) for s in S))
                for g in itertools.permutations(range(t)))
    print('order type (labels highest -> lowest per coordinate):', ' '.join(S))
    print('canonical representative of its orbit:', ' '.join(canon))
for a in range(t):
    print(f'  point {a} beats', [b for b in range(t) if b != a
                                 and sum(1 for i in range(5) if pts[a][i] > pts[b][i]) >= 3])
src = [a for a in range(t) if all(sum(1 for i in range(5) if pts[a][i] > pts[b][i]) >= 3
                                  for b in range(t) if b != a)]
print(f'source (a point beating all others): {src if src else "none"}')
if len(sys.argv) > 2:
    e = F(sys.argv[2])
    ok = best1 == best2 == e
    print(f'V equals {e}: {ok}')
    sys.exit(0 if ok else 1)
