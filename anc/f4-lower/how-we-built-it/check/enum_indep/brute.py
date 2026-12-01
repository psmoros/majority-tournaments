"""brute.py -- lens enum-indep: naive third check for t = 3, 4 (definition only).

Every sorted 7-multiset of orders is mapped to its canonical form by trying ALL t!
relabellings (no i0 = 0 shortcut, no restricted relabelling set); the set of distinct
canonical forms is the orbit list.  No-source is tested straight from the definition
(positions in the list, >= 4 of 7).  Orbit size counted as the number of distinct
ordered 7-tuples in the orbit via (#distinct sorted relabelled tuples) * 7!/prod mult!.
Output: orbit counts (all, no-source), labelled no-source sum, hashsum base 120.
usage: python -I brute.py T
"""
import itertools, math, sys
from collections import Counter

t = int(sys.argv[1])
P = list(itertools.permutations(range(t)))
idx = {p: i for i, p in enumerate(P)}
G = P  # relabellings g: label j -> g[j]
act = [[idx[tuple(g[j] for j in P[i])] for i in range(len(P))] for g in G]


def no_source(T):
    for a in range(t):
        if all(sum(1 for i in T if P[i].index(a) > P[i].index(b)) >= 4 for b in range(t) if b != a):
            return False
    return True


canon = {}
for T in itertools.combinations_with_replacement(range(len(P)), 7):
    imgs = set(tuple(sorted(a[i] for i in T)) for a in act)
    c = min(imgs)
    if c not in canon:
        mult = Counter(T)
        den = 1
        for m in mult.values():
            den *= math.factorial(m)
        canon[c] = len(imgs) * (5040 // den)
ns = [c for c in canon if no_source(c)]
lab_all = sum(canon.values())
lab_ns = sum(canon[c] for c in ns)
h = sum(sum(c[k] * 120 ** k for k in range(7)) for c in ns) % (1 << 64)
print(f"t={t} brute_all_orbits={len(canon)} brute_labelled_all={lab_all} brute_no_source_orbits={len(ns)} "
      f"brute_labelled_no_source={lab_ns} brute_hashsum_ns={h} min_first_entry={min(c[0] for c in canon)} "
      f"max_first_entry={max(c[0] for c in canon)}")
