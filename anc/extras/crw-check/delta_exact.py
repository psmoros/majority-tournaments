# crw-check: three exact methods for delta(K) = E[sup_r (Fhat(r) - r)], Fhat(r) = (1/K) #{i : X_i < r},
# X_1..X_K iid uniform[0,1] (CRW arXiv 2504.20372v3, Lemma 2 / Remark 1). Only Python fractions; no floats in the
# exact parts.
#  A  closed form (skeptic's): delta(K) = K!/(2 K^(K+1)) * sum_{j<K} K^j/j!
#  B  order-statistic DP: P(D+ <= e) = P(X_(j) >= j/K - e for all j), computed exactly for rational e by a
#     multinomial DP over the cells cut by the points c_j = max(0, j/K - e); P is a polynomial of degree <= K in e
#     on each piece [m/K, (m+1)/K], so E[D+] = int_0^1 (1 - P) de is integrated exactly by (K+1)-point closed
#     Newton-Cotes on each piece (weights computed exactly).  Independent of A and C.
#  C  Birnbaum-Tingey (1951) tail P(D+ > e) = e * sum_{j=0}^{floor(K(1-e))} C(K,j) (1-e-j/K)^(K-j) (e+j/K)^(j-1),
#     each term integrated exactly over e in [0, 1-j/K] by polynomial expansion in Fractions.
import sys
from fractions import Fraction as Fr
from math import comb, factorial


def delta_A(K):
    return Fr(factorial(K), 2 * K ** (K + 1)) * sum(Fr(K ** j, factorial(j)) for j in range(K))


def prob_B(K, e):
    """P(X_(j) >= c_j for all j=1..K), c_j = max(0, j/K - e), exact for rational e."""
    c = [max(Fr(0), Fr(j, K) - e) for j in range(1, K + 1)]
    # cells: [0, c_1), [c_1, c_2), ..., [c_K, 1]; constraint: #{X < c_j} <= j-1 for every j.
    pts = [Fr(0)] + c + [Fr(1)]
    # dp[n] = sum over placements of n points so far of prod len^cnt / cnt!  (then times K!)
    dp = {0: Fr(1)}
    for idx in range(len(pts) - 1):
        L = pts[idx + 1] - pts[idx]
        new = {}
        for n, w in dp.items():
            for t in range(0, K - n + 1):
                new[n + t] = new.get(n + t, Fr(0)) + w * L ** t / factorial(t)
        # after cell idx (which ends at pts[idx+1] = c_{idx+1} when idx < K), need count <= idx
        if idx < K:
            new = {n: w for n, w in new.items() if n <= idx}
        dp = new
    return dp.get(K, Fr(0)) * factorial(K)


def nc_weights(m):
    """Exact closed Newton-Cotes weights for m+1 equispaced nodes on [0,1]."""
    nodes = [Fr(i, m) for i in range(m + 1)]
    w = []
    for i in range(m + 1):
        # Lagrange basis l_i as coefficient list, integrate over [0,1]
        poly = [Fr(1)]
        den = Fr(1)
        for j in range(m + 1):
            if j == i:
                continue
            poly = [Fr(0)] + poly  # multiply by x
            for d in range(len(poly) - 1):
                poly[d] -= nodes[j] * poly[d + 1]
            den *= nodes[i] - nodes[j]
        w.append(sum(cf / (d + 1) for d, cf in enumerate(poly)) / den)
    return w


def delta_B(K):
    w = nc_weights(K)
    tot = Fr(0)
    for m in range(K):  # piece [m/K, (m+1)/K]
        a, h = Fr(m, K), Fr(1, K)
        s = sum(wi * (1 - prob_B(K, a + h * Fr(i, K))) for i, wi in enumerate(w))
        tot += h * s
    return tot


def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def ppow(p, n):
    r = [Fr(1)]
    for _ in range(n):
        r = pmul(r, p)
    return r


def delta_C(K):
    tot = Fr(0)
    for j in range(K):  # j = K term has upper limit 0
        u = 1 - Fr(j, K)
        p = pmul([Fr(0), Fr(1)], ppow([u, Fr(-1)], K - j))  # e * (u - e)^(K-j)
        if j >= 1:
            p = pmul(p, ppow([Fr(j, K), Fr(1)], j - 1))      # (e + j/K)^(j-1)
        # j = 0: (e + 0)^(-1) cancels the leading e: e * (1-e)^K * e^(-1) = (1-e)^K
        if j == 0:
            p = ppow([Fr(1), Fr(-1)], K)
        integ = sum(cf * u ** (d + 1) / (d + 1) for d, cf in enumerate(p))
        tot += comb(K, j) * integ
    return tot


if __name__ == "__main__":
    KB = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    print("printed by CRW Remark 1: delta(2)=3/8, delta(3)=17/54, delta(4)=71/256")
    for K in range(1, KB + 1):
        a, b, c = delta_A(K), delta_B(K), delta_C(K)
        print("K=%2d A=%s B_eq_A=%s C_eq_A=%s A~%.9f" % (K, a, a == b, a == c, float(a)))
    for K in (2, 3, 4):
        print("check printed K=%d:" % K, delta_A(K), delta_A(K) == {2: Fr(3, 8), 3: Fr(17, 54), 4: Fr(71, 256)}[K])
