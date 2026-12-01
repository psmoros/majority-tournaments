# t1_constants.py (lens proof-audit): exact constants of the net construction (Lemma 4.1) for c = 99/100, Fractions only.
from fractions import Fraction as F
from math import comb
c = F(99, 100)
N = 1
while not F(7, N) < 1 - c: N += 1
theta = (1 - c - F(7, N)) / 14
# Y = {z/N : z in Z^7, z >= 0, sum z/N < c + 7/N}  <=>  sum z < N*c + 7  <=> sum z <= Smax
Smax = 0
while F(Smax + 1, N) < c + F(7, N): Smax += 1
M = comb(Smax + 7, 7)   # number of z in Z^7_{>=0} with sum z <= Smax
min_delta = (1 - F(Smax, N)) / 7
print(f"c={c} least N with 7/N < 1-c: N={N} (check 7/{N-1} < 1-c: {F(7,N-1) < 1-c})")
print(f"theta=(1-c-7/N)/14={theta}  2*theta={2*theta}")
print(f"Y: integer vectors z>=0 with sum z <= Smax={Smax} (Smax/N < c+7/N: {F(Smax,N) < c+F(7,N)}, (Smax+1)/N < c+7/N: {F(Smax+1,N) < c+F(7,N)})")
print(f"M=|Y|=C({Smax+7},7)={M} ~ {float(M):.6e}")
print(f"min delta_y=(1-Smax/N)/7={min_delta} > 2theta: {min_delta > 2*theta}")
print(f"perturbation bound s < theta/(6M) = {theta/(6*M)} ~ {float(theta/(6*M)):.6e}")
# collision example in A_0 (wording slip G4): y=0 and y=(1/N)(1,...,1) give the same a_y
def a_of(z):
    y = [F(x, N) for x in z]; d = (1 - sum(y)) / 7; return tuple(v + d for v in y)
print("a_y(0)==a_y((1/N)*ones):", a_of([0]*7) == a_of([1]*7), a_of([0]*7)[0])
# Lemma 5.1 needs c >= 4/7, Section 7 needs c >= 1/2 for |A| >= 7
print("c>=4/7:", c >= F(4,7), " c>=1/2:", c >= F(1,2), " c<1:", c < 1)
# brute-force check of the net-with-margin step on random rational x (sum x <= c): y=ceil(Nx)/N lies in Y and a_y > x + 2theta
import random, math
random.seed(1); bad = 0
for _ in range(20000):
    w = [random.random() ** random.choice([1, 3, 8]) for _ in range(7)]
    tot = sum(w); scale = F(random.randint(1, 10**6), 10**6) * c
    x = [F(v).limit_denominator(10**9) / F(tot).limit_denominator(10**9) * scale for v in w]
    if sum(x) > c: continue
    z = [math.ceil(v * N) for v in x]
    if not (sum(z) <= Smax and all(zz >= 0 for zz in z)): bad += 1; continue
    a = a_of(z)
    if not all(a[i] > x[i] + 2 * theta for i in range(7)): bad += 1
print("net-with-margin random test (20000 x): failures", bad)
