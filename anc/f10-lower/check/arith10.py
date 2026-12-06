"""Exact arithmetic of Lemma 4 and of the bridge margin in PROOF.md at
(k, t, D) = (10, 7, 19). Python standard library only (fractions)."""
from fractions import Fraction as Fr
k, t = 10, 7; D = 2*k - 1
c7 = Fr(2*t*k, D*(t+1)); V = Fr(D*(t+1), 2*t)
print("c_7 =", c7, " V = D(t+1)/(2t) =", V, " D(t+1) =", D*(t+1), "(even)" if (D*(t+1)) % 2 == 0 else "(odd)")
assert c7 == Fr(35, 38) and V == Fr(76, 7) and c7 == k / V
thr = Fr(D*(t+1), 2*t) - k + 1
print("threshold: (k-1+delta) c_7/k < 1 iff delta <", thr, "=", float(thr))
assert thr == Fr(13, 7)
theta = Fr(599, 700); delta = 1 + theta
print("theta =", theta, " delta =", delta, " delta < 13/7:", delta < thr, " 13/7 - delta =", thr - delta)
assert delta < thr and delta == Fr(1299, 700)
print("(k-1+delta) c_7 / k =", (k - 1 + delta) * c7 / k, "< 1:", (k - 1 + delta) * c7 / k < 1)
kappa = (k - 1 + delta + k / c7) / 2; beta = kappa / V
print("kappa =", kappa, " k-1+delta =", k - 1 + delta, " k/c_7 =", k / c7, " kappa > k-1+delta:", kappa > k - 1 + delta)
print("beta = kappa/V = sum u =", beta, "=", float(beta), " beta < 1:", beta < 1)
assert kappa == Fr(15199, 1400) and beta == Fr(15199, 15200) and kappa > k - 1 + delta and beta < 1
tau = Fr(43, 25)
print("bridge W(4, 43/25): 43/25 - theta =", tau - theta, "< 1:", tau - theta < 1, " (needs theta > 18/25 =", Fr(18, 25), ")")
assert tau - theta < 1
print("route lower bound 7/4 (object of Section 4 remark):", Fr(7, 4) < delta, " margin delta - 7/4 =", delta - Fr(7, 4), "; 13/7 - 7/4 =", thr - Fr(7, 4))
print("controls: theta = 499/700 and 524/700 lie below 3/4 = 525/700:", Fr(499, 700) < Fr(3, 4), Fr(524, 700) < Fr(3, 4))
print("ARITH10 OK")
