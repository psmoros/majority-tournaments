#!/usr/bin/env python3
"""arith.py -- second program: the exact arithmetic linking PS-W(6, delta) to S_6 at k (Theorem Q''' of PROOF.md),
and the base-step inequalities of PROOF.md Lemma 4.4 (k = 8; the k = 9 line is not used). Fractions only."""
from fractions import Fraction as Fr
t = 6
for k in range(5, 11):
    D = 2 * k - 1
    c6 = Fr(2 * t * k, D * (t + 1))
    odd = (D * (t + 1)) % 2 == 1
    thr = Fr(2 * k + 5, 12)   # largest delta with (k-1+delta)/k * c_6 <= 1
    print('k=%d D=%d c_6=%s D(t+1)=%d odd=%s  (k-1+delta)/k*c_6 at delta=(2k+5)/12: %s  threshold (2k+5)/12=%s' %
          (k, D, c6, D * (t + 1), odd, (k - 1 + thr) / k * c6, thr))
d8 = Fr(7, 4); d9 = Fr(23, 12)
print('k=8: delta=7/4 theta=%s bridge 43/25 < 7/4: %s ; k=9: delta=23/12 theta=%s bridge 15/8 < 23/12: %s' %
      (d8 - 1, Fr(43, 25) < d8, d9 - 1, Fr(15, 8) < d9))
print('O_n lower bound 2-2/n at n=6: %s (< 7/4: %s)' % (2 - Fr(2, 6), 2 - Fr(2, 6) < d8))
