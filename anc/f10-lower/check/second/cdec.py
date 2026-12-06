#!/usr/bin/env python3
"""cdec.py -- second program. Decides C(t, tau) through the grid form of Lemma C (ii) (PROOF.md
Section 3), written from the definitions of e, Estar and C(t, tau) there; Python fractions only.
Cases: N_I >= 1 and a nonempty multiset (N_j) of positive integers with N_I + sum N_j <= t.
Cell (case, a), g_a = a/K: value (tau - g_{a+1})^2 / N_I - sum_j Estar(N_j, g_a); C(t, tau) follows if all > 0.
Also prints the t = 7 base-step arithmetic 43/25 - theta < 1 for theta = 599/700.
usage: cdec.py t TAUP TAUQ K"""
import sys
from fractions import Fraction as Fr

def e(N, q, g):
    r = N + 1 - q
    if g < Fr(q, N + 1):
        return Fr(N, 2 * (N + 1))
    return (1 - g * g / q - (1 - g) ** 2 / r) / 2

def estar(N, g):
    return max(e(N, q, g) for q in range(1, N + 1))

def parts(total_max, maxpart):
    # non-increasing lists of positive integers with sum <= total_max, parts <= maxpart (including the empty list)
    yield []
    for p in range(min(total_max, maxpart), 0, -1):
        for rest in parts(total_max - p, p):
            yield [p] + rest

t, tau, K = int(sys.argv[1]), Fr(int(sys.argv[2]), int(sys.argv[3])), int(sys.argv[4])
cases = [(NI, P) for NI in range(1, t) for P in parts(t - NI, t) if P]
fails = 0; best = None; failcases = set()
ES = {}
for a in range(K):
    ga = Fr(a, K)
    for N in range(1, t):
        ES[(N, a)] = estar(N, ga)
for NI, P in cases:
    for a in range(K):
        v = (tau - Fr(a + 1, K)) ** 2 / NI - sum(ES[(N, a)] for N in P)
        if v <= 0:
            fails += 1; failcases.add((NI, tuple(P)))
        if best is None or v < best[0]:
            best = (v, NI, tuple(P), Fr(a, K))
print("C(%d, %s): cases %d x intervals %d; failures %d; failing cases %s; least cell value %s at N_I=%d (N_j)=%s g_a=%s"
      % (t, tau, len(cases), K, fails, sorted(failcases), best[0], best[1], best[2], best[3]))
th = Fr(599, 700)
print("t=7 base arithmetic: 43/25 - 599/700 = %s (< 1: %s)" % (Fr(43, 25) - th, Fr(43, 25) - th < 1))
