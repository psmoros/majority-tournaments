# crw-check: F(k) <= K_CRW(k) := min{K : delta(K) < 1/(4k-2)} (CRW Remark 1 + reduction, see NOTES.md).
# Exact integer arithmetic with the closed form (method A of delta_exact.py, verified = methods B, C for K <= 14):
#   delta(K) = S(K) / (2 K^(K+1)),  S(K) = sum_{j<K} K^j * K!/j!  (integer).
#   delta(K) < 1/(4k-2)  <=>  (4k-2) * S(K) < 2 K^(K+1).
# Cross-check of the decisive pair (K_CRW - 1, K_CRW) with the Birnbaum-Tingey method C for k <= KC.
import sys
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from delta_exact import delta_C

KC = int(sys.argv[1]) if len(sys.argv) > 1 else 5

def S(K):
    tot, term = 0, 1  # term = K^j * K!/j! built from j=K-1 downward: K!/(K-1)! = K
    # direct: K!/j! = prod_{i=j+1}^{K} i
    tot = 0
    f = 1  # K!/j! for j = K
    for j in range(K, 0, -1):
        f *= j          # now f = K!/(j-1)!
        tot += K ** (j - 1) * f
    return tot

def delta(K):
    return Fr(S(K), 2 * K ** (K + 1))

cache = {}
print("k  thr=1/(4k-2)  K_CRW  delta(K_CRW-1)  delta(K_CRW)  margin_below_thr  C(2k-1,k)")
Kcur = 1
for k in range(2, 11):
    t = Fr(1, 4 * k - 2)
    K = Kcur
    while not (delta(K) < t):
        K += 1
    Kcur = K
    d0, d1 = delta(K - 1), delta(K)
    assert d0 >= t > d1
    line = "%-2d 1/%-3d %6d  %.6f  %.6f  %.3e  %d" % (k, 4 * k - 2, K, float(d0), float(d1), float(t - d1), comb(2 * k - 1, k))
    if k <= KC:
        c0, c1 = delta_C(K - 1), delta_C(K)
        line += "  BT_check=%s" % (c0 == d0 and c1 == d1)
    print(line, flush=True)
# monotonicity of delta on 1..Kcur (so min K is also the point after which every K works)
prev = delta(1)
mono = True
for K in range(2, Kcur + 1):
    d = delta(K)
    if not d < prev:
        mono = False; print("non-monotone at", K)
    prev = d
print("delta strictly decreasing on K=1..%d: %s" % (Kcur, mono))
