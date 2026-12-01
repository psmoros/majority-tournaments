# verify_k4.py (k4-census): independent checker, Python standard library only (fractions, itertools); no LP
# solver, no numpy, does not import k4lp or read enum7 code.
# usage: verify_k4.py t c CERTFILE [CERTFILE...] [--complete]
# For each line "i0..i6 | size | den | u_0 .. u_{t-1} | piece:w;piece:w;...":
#  - type: coordinate i lists the points lowest->highest as the i_i-th permutation of range(t) in lexicographic order;
#  - checks the type has NO source (a beats b iff a is above b in >= 4 of the 7 coordinates);
#  - checks every piece r in {0..t}^7 is admissible (every point j has rank_i(j) < r_i for >= 4 coordinates i),
#    weights are nonnegative integers summing to den;
#  - checks the tail inequalities  sum_w [r_i >= h] / den  <=  sum_{j : rank_i(j) >= h-1} u_j  for all i, h=1..t;
#  - bound = sum_j u_j must be <= c.
# With --complete (t <= 4): also checks every representative is canonical (lexicographically least sorted 7-tuple of
# permutation indices over all t! relabellings), all are distinct, the stated orbit size equals the brute-force size
# (t!/|Stab| * 7!/prod(mult!)), and the sizes sum to the number of labelled no-source 7-tuples, which is computed
# here by brute force over the positions (DP on "point 0 above b" counters; a source is unique since 7 is odd).
import sys, itertools, math
from fractions import Fraction as F
D = 7; K = 4
t = int(sys.argv[1]); c = F(sys.argv[2])
files = [a for a in sys.argv[3:] if not a.startswith('--')]
complete = '--complete' in sys.argv
P = list(itertools.permutations(range(t)))
INDEX = {p: n for n, p in enumerate(P)}
def rank_of(idx):
    rk = [[0]*D for _ in range(t)]
    for i, a in enumerate(idx):
        for q, j in enumerate(P[a]): rk[j][i] = q
    return rk
def canon_and_size(idx):
    best = None; images = set()
    for pi in P:  # relabel point j -> pi[j]
        img = tuple(sorted(INDEX[tuple(pi[j] for j in P[a])] for a in idx))
        images.add(img)
        if best is None or img < best: best = img
    mult = 1
    for v in set(idx): mult *= math.factorial(idx.count(v))
    return best, len(images) * (math.factorial(D) // mult)
n = 0; bad = 0; worst = F(0); seen = set(); sizesum = 0; worst_line = None
for fn in files:
    for line in open(fn):
        parts = [x.strip() for x in line.split('|')]
        idx = tuple(map(int, parts[0].split())); size = int(parts[1]); den = int(parts[2])
        u = [F(x) for x in parts[3].split()]
        pcs = []
        for tok in parts[4].split(';'):
            a, b = tok.split(':'); pcs.append((tuple(int(ch) for ch in a), int(b)))
        n += 1; ok = True
        rk = rank_of(idx)
        for a in range(t):
            if all(sum(1 for i in range(D) if rk[a][i] > rk[b][i]) >= K for b in range(t) if b != a): ok = False
        if len(u) != t or sum(w for _, w in pcs) != den or any(w < 0 for _, w in pcs): ok = False
        for r, w in pcs:
            if len(r) != D or any(x < 0 or x > t for x in r): ok = False; continue
            for j in range(t):
                if sum(1 for i in range(D) if rk[j][i] < r[i]) < K: ok = False
        for i in range(D):
            for h in range(1, t+1):
                G = F(sum(w for r, w in pcs if r[i] >= h), den)
                U = sum((u[j] for j in range(t) if rk[j][i] >= h-1), F(0))
                if G > U: ok = False
        bnd = sum(u, F(0))
        if bnd > c: ok = False
        if bnd > worst: worst = bnd; worst_line = idx
        if complete:
            cf, sz = canon_and_size(idx)
            if cf != idx or sz != size or idx in seen: ok = False
            seen.add(idx); sizesum += size
        if not ok: bad += 1
print(f't={t} c={c} lines={n} bad={bad} max_bound={worst} (= {float(worst):.9f}) at {worst_line}')
if complete:
    from collections import Counter
    st = Counter({tuple([0]*(t-1)): 1})
    for i in range(D):
        new = Counter()
        for s, cnt in st.items():
            for p in P:
                pos0 = p.index(0)
                new[tuple(s[b-1] + (pos0 > p.index(b)) for b in range(1, t))] += cnt
        st = new
    nosrc = math.factorial(t)**D - t * sum(cnt for s, cnt in st.items() if min(s) >= K)
    print(f'completeness: distinct canonical reps {len(seen)}, orbit-size sum {sizesum}, labelled no-source count {nosrc}, match={sizesum == nosrc}')
print('PASS' if bad == 0 and (not complete or sizesum == nosrc) else 'FAIL')
