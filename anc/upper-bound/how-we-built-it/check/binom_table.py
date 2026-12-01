"""C(2k-1,k) against Fidler 2011 Table 1 (quoted) and a recomputation of Fidler's Theorem 2 function F*(k,2k-1)."""
from math import comb
from functools import lru_cache
TABLE1 = {2: 3, 3: 12, 4: 44, 5: 160, 6: 587, 7: 2177}  # Fidler 2011, Table 1 (papers/fidler2011.txt line 41-42)

@lru_cache(None)
def Fstar(t, m):  # Fidler Theorem 2
    if t == 1: return m
    if t == m: return 1
    if m >= 3 and t == 2: return m * (m - 1) // 2
    if m >= 3 and t == m - 1: return 2 * m - 3
    assert t > 2 and m > t + 1
    return 1 + Fstar(t, m - 1) + Fstar(t - 1, m - 1)

# Theorem B's function satisfies Fidler's recurrence without the +1 and his boundary values
for m in range(1, 15):
    for t in range(1, m + 1):
        assert comb(m, 1) == m and comb(m, m) == 1
        if 1 < t < m: assert comb(m, t) == comb(m - 1, t) + comb(m - 1, t - 1)
        assert comb(m, t - 1) == comb(m, m - t + 1)
        if t < m: assert comb(m - 1, m - t - 1) == comb(m - 1, t)
print("k | C(2k-1,k) | Fidler Table 1 | recomputed F*(k,2k-1) (Thm 2) | difference")
for k in range(2, 8):
    print(f"{k} | {comb(2*k-1,k)} | {TABLE1[k]} | {Fstar(k,2*k-1)} | {TABLE1[k]-comb(2*k-1,k)}")
    assert Fstar(k, 2 * k - 1) == TABLE1[k]
print("C(m,t) vs Fidler Thm 2 F*(t,m), m=3..7 (A-side bound / Fidler):")
for m in range(3, 8):
    print(m, [(t, comb(m, t), Fstar(t, m)) for t in range(1, m + 1)])
