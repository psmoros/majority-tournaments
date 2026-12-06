"""Check at (k,7) (evidence, not a proof step); imports frlib.py from this file's folder via sys.path, so it runs
under python -I -B. Exact FR (Fractions simplex with primal and dual certificates; frlib.py) on random strict
types and on Borda-balanced types (8 order/reverse pairs + one triple of orders whose ranks sum to 12 for every point:
every point has rank sum D(t+1)/2). Asserts primal/dual feasibility, equal objectives, FR <= c_7 = 14k/(8(2k-1)).
Args: k nrandom nbalanced seed."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frlib import ranks, Amat, simplex_dual
k, n, nb, seed = map(int, sys.argv[1:5]); t = 7; D = 2*k - 1; c7 = Fr(2*t*k, D*(t+1)); random.seed(seed)
def check(s):
    rk = ranks(s, t); A = Amat(rk, t, D)
    y, val, u = simplex_dual(A, k, t)
    ok = all(x >= 0 for x in u) and all(sum(A[j][jp]*u[jp] for jp in range(t)) >= k for j in range(t)) \
         and all(x >= 0 for x in y) and all(sum(A[j][jp]*y[j] for j in range(t)) <= 1 for jp in range(t)) and sum(u) == val
    return ok, val, rk
def balanced():
    while True:
        r1 = list(range(1, t+1)); r2 = random.sample(r1, t); r3 = [3*(t+1)//2 - a - b for a, b in zip(r1, r2)]
        if sorted(r3) == r1: break
    trip = [r1, r2, r3]; perm = random.sample(range(t), t)
    orders = []
    for r in trip:  # rank vector (point -> rank) to order (list of points, rank 1 first), points relabelled by perm
        o = [None]*t
        for pnt in range(t): o[r[pnt]-1] = perm[pnt]
        orders.append(o)
    for _ in range((D - 3)//2):
        o = random.sample(range(t), t); orders += [o, o[::-1]]
    random.shuffle(orders); return orders
mx = Fr(0); bad = 0
for _ in range(n):
    ok, val, _ = check([random.sample(range(t), t) for _ in range(D)])
    if not ok or val > c7: bad += 1
    mx = max(mx, val)
print("k=%d t=7 D=%d: %d random strict types, certificate/bound failures %d, max FR %s (%.6f) vs c_7 = %s (%.6f)" % (k, D, n, bad, mx, float(mx), c7, float(c7)))
mxb = Fr(0); badb = 0; eq = 0
for _ in range(nb):
    s = balanced(); ok, val, rk = check(s)
    assert all(sum(r) == D*(t+1)//2 for r in rk)
    if not ok or val > c7: badb += 1
    eq += (val == c7); mxb = max(mxb, val)
print("k=%d: %d Borda-balanced types (rank sums all %d), failures %d, max FR %s, number with FR = c_7: %d" % (k, nb, D*(t+1)//2, badb, mxb, eq))
