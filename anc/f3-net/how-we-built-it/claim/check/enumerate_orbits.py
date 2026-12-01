#!/usr/bin/env python
"""Enumerator 1 (lens enum-py): brute-force canonicalisation of ALL m^5 five-tuples of strict orders
of t labelled points (m = t!), vectorised with numpy.

Convention (shared with another lens): a strict order of t points is the string of point labels
0..t-1 from the HIGHEST coordinate value to the LOWEST. A type is its 5 strings sorted ascending.
Canonical representative = lexicographically smallest sorted 5-tuple over all t! relabellings.

Orbit sizes come from np.unique counts over all m^5 tuples (each tuple counted once), and are
cross-checked against orbit-stabiliser: |G| / |Stab| with G = S_t x S_5.
Usage: enumerate_orbits.py t outfile
"""
import sys, itertools, math, time
import numpy as np

t = int(sys.argv[1]); out = sys.argv[2]
t0 = time.time()
orders = sorted(''.join(map(str, p)) for p in itertools.permutations(range(t)))
m = len(orders); idx = {s: i for i, s in enumerate(orders)}
perms = list(itertools.permutations(range(t)))
# table[g][o] = index of order o after relabelling point a -> g[a]
table = np.array([[idx[''.join(str(g[int(ch)]) for ch in s)] for s in orders] for g in perms], dtype=np.int16)

N = m ** 5
codes = np.arange(N, dtype=np.int64)
arr = np.empty((N, 5), dtype=np.int16)
x = codes.copy()
for c in range(4, -1, -1):          # digit 0 is most significant
    arr[:, c] = x % m; x //= m
del x
w = np.array([m ** 4, m ** 3, m ** 2, m, 1], dtype=np.int64)
best = None
for gi in range(len(perms)):
    mp = table[gi][arr]
    mp.sort(axis=1)
    enc = mp.astype(np.int64) @ w
    best = enc if best is None else np.minimum(best, enc)
    del mp, enc
reps, counts = np.unique(best, return_counts=True)
assert int(counts.sum()) == N

def decode(code):
    d = []
    for _ in range(5):
        d.append(int(code % m)); code //= m
    return d[::-1]

G = math.factorial(t) * 120
lines = []
tot = 0
for code, cnt in zip(reps.tolist(), counts.tolist()):
    tup = decode(code)
    # orbit-stabiliser cross-check
    stab_t = sum(1 for gi in range(len(perms)) if sorted(int(table[gi][o]) for o in tup) == tup)
    mult = 1
    for o in set(tup):
        mult *= math.factorial(tup.count(o))
    stab = stab_t * mult
    assert G % stab == 0 and G // stab == cnt, (tup, cnt, stab)
    tot += cnt
    lines.append(' '.join(orders[o] for o in tup) + f' {cnt}')
assert tot == N
with open(out, 'w') as f:
    f.write('\n'.join(lines) + '\n')
print(f't={t} m={m} tuples={N} orbits={len(reps)} sum_sizes={tot} '
      f'orbit-stabiliser check OK, time {time.time()-t0:.1f}s')
