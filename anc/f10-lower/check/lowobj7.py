"""Exact check of the failing control instances of FP*(7, theta) for theta below 3/4 (argument: a *_bad.txt file).
For an instance (rows G_j as 7-bit codes, item e = bit 6-e; caps c_j) and a rational separating vector w:
x(theta) = M^{-1}(c - theta 1) (exact), A = max{w(L) : |L cap G_j| <= c_j for all j}. The instance fails at theta iff
w.x(theta) > A (then x is not in conv(Y_c)); w.x is affine in theta, so the exact failure range is theta < theta*.
Prints theta*, delta* = 1 + theta*, and checks that x(theta) is in (0,1)^7 on the failure range near theta*.
A failing instance at theta gives (by continuity, points u = M^{-1}(c - theta' 1) with theta' slightly above theta,
which need caps floor(u(G_j) + 1 + theta) = c_j) a family + 7 cut sets on which PS-W(7, 1 + theta) fails."""
import sys
from fractions import Fraction as Fr
N = 7
def solve(S, rhs):
    A = [[Fr((S[i] >> (N - 1 - e)) & 1) for e in range(N)] + [rhs[i]] for i in range(N)]
    for col in range(N):
        piv = next(r for r in range(col, N) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]; pv = A[col][col]; A[col] = [v / pv for v in A[col]]
        for r in range(N):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    return [A[e][N] for e in range(N)]
best = None
for line in open(sys.argv[1]):
    t = line.split(); i = t.index('rows'); S = list(map(int, t[i+1:i+8])); j = t.index('caps'); c = list(map(int, t[j+1:j+8]))
    wi = t.index('w'); wf = [float(z) for z in t[wi+1:wi+8]]; w = [Fr(z).limit_denominator(12) for z in wf]
    A = max(sum(w[e] for e in range(N) if (L >> (N - 1 - e)) & 1) for L in range(1 << N)
            if all(bin(L & G).count('1') <= cc for G, cc in zip(S, c)))
    x0 = solve(S, [Fr(cc) for cc in c]); x1 = solve(S, [Fr(1)] * N)       # x(theta) = x0 - theta x1
    a = sum(wi_ * v for wi_, v in zip(w, x0)); b = sum(wi_ * v for wi_, v in zip(w, x1))
    th = (a - A) / b if b != 0 else None                                      # w.x(theta) = A at theta*
    xs = [v0 - th * v1 for v0, v1 in zip(x0, x1)]
    inside = all(0 < v < 1 for v in xs)
    print("rows", S, "caps", c, "w", [str(z) for z in w], "A", A, "theta*", th, "(%.6f)" % th, "delta*", 1 + th, "x(theta*)", [str(v) for v in xs], "in (0,1):", inside)
    if inside and (best is None or th > best[0]): best = (th, S, c)
print("LARGEST exact failure threshold: theta* = %s (%.6f), so PS-W(7, delta) fails for delta < %s (%.6f) [instance %s caps %s]" % (best[0], best[0], 1 + best[0], 1 + best[0], best[1], best[2]))
