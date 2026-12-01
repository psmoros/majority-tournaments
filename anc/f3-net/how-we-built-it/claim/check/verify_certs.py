#!/usr/bin/env python3
"""Pure-Python exact verifier (lens enum-py, run 2026-11-30-0811). Standard library only: fractions, json,
gzip, itertools. No numpy/scipy, no LP solver, no floating point in any decision.

Usage:  python3 verify_certs.py T ORBITS_TXT CERTS_JSON[.gz] [--full]

Conventions. An order of t points is the string of labels 0..t-1 from the HIGHEST coordinate value to the
LOWEST. A type is a 5-tuple of such strings (coordinate i -> string S[i]); its sorted form is the 5 strings
sorted ascending; the canonical representative of an orbit under S_t (relabel points) x S_5 (permute
coordinates) is the lexicographically smallest sorted 5-tuple over all t! relabellings.

(a) Completeness of the orbit list.
    - every listed representative is sorted and canonical, and no two are equal;
    - every 5-multiset of orders (combinations_with_replacement; each 5-tuple of the domain has exactly one
      sorted form, and the multiset with multiplicities m_o stands for exactly 5!/prod(m_o!) tuples) is mapped
      to its canonical form, which must be listed; the weights summed per orbit must equal the listed orbit
      size, and summed over all multisets must equal (t!)^5;
    - Burnside's count of orbits must equal the number listed;
    - with --full: additionally loops over every one of the (t!)^5 tuples (itertools.product) and maps each
      through its sorted form to its orbit, re-counting the orbit sizes tuple by tuple.
(b) Per orbit, from the representative S alone, recomputes: positions, the source flag (a point above each
    other point in >= 3 coordinates), for t = 3 the cyclic flag; then checks EITHER a strict rational witness
    point (p >= 0, rows sum to 1, strict order in every coordinate: non-empty type) OR an emptiness certificate
    nu (sum nu = 0; every partial prefix sum of nu along every coordinate order, ranks 1..t-1, is >= 0 and at
    least one is > 0; then summing sum_j nu_j p_{j,i} over i gives 0 = sum_i sum_r prefix_{i,r} * gap_{i,r} > 0 on
    the strict region, a contradiction).
    Certificate of LPval <= c: pieces k given by rank vectors r (r_i = 0-based position of the threshold point
    in S[i], r_i = t means threshold 0); the verifier checks each piece is feasible (every point j has
    pos_i(j) >= r_i in at least 3 coordinates i with r_i < t), so L_k(p) = sum_{i: r_i<t} p[S[i][r_i]][i] >= V(p)
    on the closure; lambda >= 0, sum lambda = 1, mu >= 0, and the identity
        c - sum_k lambda_k L_k(p) = sum_{i,q} mu[i][q] g_{i,q}(p) + sum_j nu_j (1 - sum_i p[j][i])
    coefficient by coefficient (constant and all 5t variables), with g_{i,q} = p[S[i][q]][i] - p[S[i][q+1]][i]
    for q < t-1 and g_{i,t-1} = p[S[i][t-1]][i]  (these are >= 0 on the closure).
    Optional exact value: a point p* in the closure with min over ALL feasible pieces of L_k(p*) = c, which with
    non-emptiness shows sup over the type region of V = c exactly.
(c) Prints c* over non-empty orbits and its arg-max orbits, the max over no-source non-empty orbits, the max
    over with-source non-empty orbits, the max over all closures (empty orbits included), counts and timing.
"""
import sys, json, gzip, itertools, math, time
from fractions import Fraction as F

T0 = time.time()
t = int(sys.argv[1]); orb_txt = sys.argv[2]; cert_path = sys.argv[3]; full = '--full' in sys.argv
D = 5
labels = ''.join(str(j) for j in range(t))
orders = sorted(''.join(p) for p in itertools.permutations(labels))
m = len(orders)
assert m == math.factorial(t)
relabs = list(itertools.permutations(range(t)))
fails = []

def fail(msg):
    fails.append(msg)
    if len(fails) <= 20:
        print('FAIL:', msg)

def canon(tup):
    best = None
    for g in relabs:
        cand = tuple(sorted(''.join(str(g[int(ch)]) for ch in s) for s in tup))
        if best is None or cand < best:
            best = cand
    return best

# ---------------- load ----------------
listed = {}
txt_flags = {}
for ln in open(orb_txt):
    if ln.startswith('#') or not ln.strip():
        continue
    a = ln.split()
    rep = tuple(a[:5]); size = int(a[5])
    if rep in listed:
        fail(f'duplicate rep {rep}')
    listed[rep] = size
    txt_flags[rep] = (int(a[6]), int(a[7]), F(a[9]))
opener = gzip.open if cert_path.endswith('.gz') else open
with opener(cert_path, 'rt') as f:
    doc = json.load(f)
assert doc['t'] == t
certs = {}
for o in doc['orbits']:
    rep = tuple(o['rep'])
    if rep in certs:
        fail(f'duplicate cert {rep}')
    certs[rep] = o
if set(certs) != set(listed):
    fail('orbit list in txt and certificate file differ')
for rep in listed:
    if rep in certs and certs[rep]['size'] != listed[rep]:
        fail(f'size mismatch txt/json {rep}')

# ---------------- (a) completeness ----------------
for rep in listed:
    if len(rep) != 5 or any(s not in orders for s in rep):
        fail(f'bad rep {rep}'); continue
    if list(rep) != sorted(rep):
        fail(f'rep not sorted {rep}')
    if canon(rep) != rep:
        fail(f'rep not canonical {rep}')
acc = {rep: 0 for rep in listed}
nmult = 0; wsum = 0
ms_canon = {}
for ms in itertools.combinations_with_replacement(orders, 5):
    nmult += 1
    w = math.factorial(5)
    for o in set(ms):
        w //= math.factorial(ms.count(o))
    wsum += w
    c = canon(ms)
    ms_canon[ms] = c
    if c not in acc:
        fail(f'multiset {ms} maps to unlisted orbit {c}')
    else:
        acc[c] += w
assert nmult == math.comb(m + 4, 5)
if wsum != m ** 5:
    fail(f'multiset weights sum {wsum} != {m**5}')
for rep in listed:
    if acc[rep] != listed[rep]:
        fail(f'orbit size mismatch {rep}: regenerated {acc[rep]} listed {listed[rep]}')
total_listed = sum(listed.values())
# Burnside: (g, pi) fixes a tuple iff o_{pi(c)} = g.o_c ; an order is fixed by a relabelling h iff h = id.
def compose_pow(g, L):
    h = list(range(t))
    for _ in range(L):
        h = [g[x] for x in h]
    return tuple(h)
ident = tuple(range(t))
burn = 0
for g in relabs:
    for pi in itertools.permutations(range(5)):
        seen = [False] * 5; fix = 1
        for c0 in range(5):
            if seen[c0]:
                continue
            L = 0; c1 = c0
            while not seen[c1]:
                seen[c1] = True; c1 = pi[c1]; L += 1
            fix *= m if compose_pow(g, L) == ident else 0
        burn += fix
assert burn % (len(relabs) * 120) == 0
n_burn = burn // (len(relabs) * 120)
if n_burn != len(listed):
    fail(f'Burnside count {n_burn} != listed {len(listed)}')
print(f'(a) t={t}: listed orbits {len(listed)}, Burnside {n_burn}, multisets {nmult}, '
      f'weights sum {wsum} (= {m}^5 = {m**5}: {wsum == m**5}), listed sizes sum {total_listed}, '
      f'regenerated sizes match listed: {all(acc[r] == listed[r] for r in listed)}  [{time.time()-T0:.1f}s]')
if full:
    cnt = {rep: 0 for rep in listed}; ntup = 0
    for tup in itertools.product(orders, repeat=5):
        ntup += 1
        cnt[ms_canon[tuple(sorted(tup))]] += 1
    ok = ntup == m ** 5 and all(cnt[r] == listed[r] for r in listed)
    if not ok:
        fail('full tuple re-count mismatch')
    print(f'(a, --full) looped over all {ntup} tuples; per-orbit counts equal listed sizes: {ok}  [{time.time()-T0:.1f}s]')

# ---------------- (b) certificates ----------------
good = [0] * (8 ** t)
for x in range(8 ** t):
    good[x] = all(((x >> (3 * j)) & 7) >= 3 for j in range(t))

def min_all_pieces(S, pos, p):
    """exact min over ALL feasible pieces of L_k(p) (p rational), via integer scaling."""
    den = 1
    for row in p:
        for v in row:
            den = den * v.denominator // math.gcd(den, v.denominator)
    P = [[int(v * den) for v in row] for row in p]
    opts = []
    for i in range(D):
        lst = []
        for r in range(t + 1):
            pk = sum(8 ** j for j in range(t) if pos[i][j] >= r) if r < t else 0
            val = P[int(S[i][r])][i] if r < t else 0
            lst.append((pk, val))
        opts.append(lst)
    best = None
    o0, o1, o2, o3, o4 = opts
    for a0, v0 in o0:
        for a1, v1 in o1:
            s1 = a0 + a1; w1 = v0 + v1
            for a2, v2 in o2:
                s2 = s1 + a2; w2 = w1 + v2
                for a3, v3 in o3:
                    s3 = s2 + a3; w3 = w2 + v3
                    for a4, v4 in o4:
                        if good[s3 + a4]:
                            w = w3 + v4
                            if best is None or w < best:
                                best = w
    return F(best, den)

stats = []
n_exact = 0
for rep in sorted(listed):
    o = certs.get(rep)
    if o is None:
        continue
    S = rep
    pos = [{int(ch): q for q, ch in enumerate(s)} for s in S]
    src = any(all(sum(1 for i in range(D) if pos[i][j] < pos[i][k]) >= 3 for k in range(t) if k != j)
              for j in range(t))
    if bool(o['source']) != src:
        fail(f'source flag wrong {rep}')
    cyc = None
    if t == 3:
        beats = [sum(1 for k in range(t) if k != j and sum(1 for i in range(D) if pos[i][j] < pos[i][k]) >= 3)
                 for j in range(t)]
        cyc = all(b == 1 for b in beats)
        if bool(o['cyclic']) != cyc:
            fail(f'cyclic flag wrong {rep}')
    # realisability
    has_w = 'witness' in o and o['witness'] is not None
    has_e = 'empty_cert' in o and o['empty_cert'] is not None
    nonempty = None
    if has_w == has_e:
        fail(f'need exactly one of witness / empty_cert {rep}')
    elif has_w:
        p = [[F(x) for x in row] for row in o['witness']]
        ok = len(p) == t and all(len(row) == D for row in p)
        ok = ok and all(x >= 0 for row in p for x in row) and all(sum(row) == 1 for row in p)
        ok = ok and all(p[int(S[i][q])][i] > p[int(S[i][q + 1])][i] for i in range(D) for q in range(t - 1))
        if not ok:
            fail(f'bad witness {rep}')
        else:
            nonempty = True
    else:
        nu = [F(x) for x in o['empty_cert']]
        prefs = []
        for i in range(D):
            a = F(0)
            for q in range(t - 1):
                a += nu[int(S[i][q])]; prefs.append(a)
        ok = len(nu) == t and sum(nu) == 0 and all(x >= 0 for x in prefs) and any(x > 0 for x in prefs)
        if not ok:
            fail(f'bad emptiness certificate {rep}')
        else:
            nonempty = False
    if txt_flags[rep][0] != int(bool(nonempty)) or txt_flags[rep][1] != int(src):
        fail(f'txt flags disagree {rep}')
    # LP certificate
    c = F(o['c'])
    lam = [(tuple(r), F(l)) for r, l in o['lambda']]
    nu = [F(x) for x in o['nu']]
    mu = [[F(x) for x in row] for row in o['mu']]
    ok = len(nu) == t and len(mu) == D and all(len(row) == t for row in mu) and len(lam) > 0
    ok = ok and all(l >= 0 for _, l in lam) and sum(l for _, l in lam) == 1
    ok = ok and all(v >= 0 for row in mu for v in row)
    for r, _ in lam:
        if len(r) != D or any(not (0 <= x <= t) for x in r):
            ok = False; break
        for j in range(t):
            if sum(1 for i in range(D) if r[i] < t and pos[i][j] >= r[i]) < 3:
                ok = False
    if ok:
        # identity: coefficient of constant and of each p[j][i]
        lhs = {(j, i): F(0) for j in range(t) for i in range(D)}
        for r, l in lam:
            for i in range(D):
                if r[i] < t:
                    lhs[(int(S[i][r[i]]), i)] -= l
        rhs = {(j, i): F(0) for j in range(t) for i in range(D)}
        for i in range(D):
            for q in range(t):
                rhs[(int(S[i][q]), i)] += mu[i][q]
                if q < t - 1:
                    rhs[(int(S[i][q + 1]), i)] -= mu[i][q]
        for j in range(t):
            for i in range(D):
                rhs[(j, i)] -= nu[j]
        ok = (c == sum(nu)) and all(lhs[k] == rhs[k] for k in lhs)
    if not ok:
        fail(f'LP certificate fails {rep}')
    if txt_flags[rep][2] != c:
        fail(f'txt bound disagrees {rep}')
    exact = False
    if ok and o.get('primal'):
        p = [[F(x) for x in row] for row in o['primal']]
        okp = all(sum(row) == 1 for row in p) \
            and all(p[int(S[i][q])][i] >= p[int(S[i][q + 1])][i] for i in range(D) for q in range(t - 1)) \
            and all(p[int(S[i][t - 1])][i] >= 0 for i in range(D))
        if okp and min_all_pieces(S, pos, p) == c:
            exact = True; n_exact += 1
    stats.append((rep, listed[rep], nonempty, src, cyc, c, exact, ok))
print(f'(b) checked {len(stats)} orbits  [{time.time()-T0:.1f}s]')

# ---------------- (c) summary ----------------
def mx(rows):
    if not rows:
        return None, []
    v = max(r[5] for r in rows)
    return v, [r for r in rows if r[5] == v]
ne = [r for r in stats if r[2] is True]
em = [r for r in stats if r[2] is False]
print(f'(c) t={t}: orbits {len(stats)}; non-empty {len(ne)} (tuples {sum(r[1] for r in ne)}); '
      f'empty {len(em)} (tuples {sum(r[1] for r in em)}); certificates valid {sum(r[7] for r in stats)}; '
      f'exact LP value proved (primal point) {n_exact}')
v, arg = mx(ne)
print(f'    c* (max certified bound over non-empty orbits) = {v} ~ {float(v) if v is not None else None:.10f}; '
      f'c* < 1: {v < 1}; arg-max orbits: {len(arg)} (all exact value: {all(r[6] for r in arg)}); first: {" ".join(arg[0][0])} size {arg[0][1]} source {arg[0][3]}')
for name, rows in (('no-source', [r for r in ne if not r[3]]), ('with-source', [r for r in ne if r[3]])):
    v2, a2 = mx(rows)
    print(f'    non-empty {name}: {len(rows)} orbits, tuples {sum(r[1] for r in rows)}, max bound {v2} ~ {float(v2):.10f}, '
          f'arg-max orbits {len(a2)}, first {" ".join(a2[0][0])}')
if t == 3:
    rows = [r for r in ne if r[4]]
    v3, a3 = mx(rows)
    print(f'    non-empty cyclic: {len(rows)} orbits, tuples {sum(r[1] for r in rows)}, max bound {v3}, first {" ".join(a3[0][0])}')
va, aa = mx(stats)
print(f'    max bound over ALL closures (empty orbits included) = {va}; arg-max orbits {len(aa)}')
print(f'    no non-empty no-source orbit has bound >= 1: {all(r[5] < 1 for r in ne if not r[3])}')
# Added by the run's lead session (2026-11-30, after the breaker-proof review): the decisive test of route R1 is part
# of the verdict, so a valid certificate with a bound >= 1 makes the run fail instead of only printing 'c* < 1: False'.
if va is None or va >= 1:
    fails.append('max certified bound over all closures is not < 1 (route R1 needs every closure bound < 1)')
    print('FAIL: max certified bound over all closures is not < 1')
print(f'RESULT t={t}: {"ALL CHECKS PASSED" if not fails else str(len(fails)) + " FAILURES"}  total time {time.time()-T0:.1f}s')
sys.exit(1 if fails else 0)
