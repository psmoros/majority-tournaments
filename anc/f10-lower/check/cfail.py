"""Per-case report of the cell test of Lemma C (ii) (grid form) of PROOF.md for the inequality C(t,tau).
(Same program as ../../f8-lower/check/cfail.py apart from this header.) Python fractions only.
Args: t tau_num tau_den K. Prints failing cases (N_I, multiset) with the number of failing cells and least slack."""
import sys
from fractions import Fraction as Fr
t, tn, td, K = map(int, sys.argv[1:5]); tau = Fr(tn, td)
def e(N, q, g):
    r = N + 1 - q
    if g < Fr(q, N+1): return Fr(N, 2*(N+1))
    return (1 - g*g/q - (1-g)**2/r)/2
def Estar(N, g): return max(e(N, q, g) for q in range(1, N+1))
def parts(total):
    out = []
    def rec(rem, mx, cur):
        for p in range(min(rem, mx), 0, -1):
            out.append(cur + [p]); rec(rem - p, p, cur + [p])
    rec(total, total, []); return out
cases = [(NI, P) for NI in range(1, t) for P in parts(t - NI)]
grid = [Fr(a, K) for a in range(K+1)]
E = {N: [Estar(N, g) for g in grid] for N in range(1, t)}
tot = 0; minslack = None; arg = None
for (NI, P) in cases:
    f = 0; ms = None
    for a in range(K):
        s = (tau - grid[a+1])**2 / NI - sum(E[N][a] for N in P)
        if s <= 0: f += 1
        if ms is None or s < ms: ms, ga = s, grid[a]
    tot += f
    if minslack is None or ms < minslack: minslack, arg = ms, (NI, P, ga)
    if f: print("  FAIL case N_I=%d N_j=%s: %d failing cells, least slack %s (%.6f) at g_a=%s" % (NI, P, f, ms, float(ms), ga))
print("t=%d tau=%s K=%d: cases %d x intervals %d; failures %d; min slack %s (%.6f) at %s" % (t, tau, K, len(cases), K, tot, minslack, float(minslack), arg))
