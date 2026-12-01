"""burnside.py -- lens enum-indep, run 2026-11-30-2246 (written from the definition only).

Counts, for t = 3, 4, 5, the orbits of 7-tuples of orders of t points under
G = S_t (relabel points) x S_7 (permute coordinates):
  (a) all orbits, (b) no-source orbits,
by Burnside's lemma summed over conjugacy classes of S_t x S_7 (no orbit enumeration),
and the labelled no-source count by a separate DP over the 7 coordinates
(#with-source = t * #(point 0 is a source), since a source is unique: 7 is odd, so
"beats" is a tournament).

Fixed points of (g, sigma): T fixed iff T[sigma(c)] = g.T[c] for every c.  Along a cycle
of sigma of length L the entries are x, g.x, ..., g^{L-1}.x with g^L.x = x.  The count of
admissible x per cycle is computed by direct application of the action (no formula assumed).
Fixed points with a source s: DP over the cycles of sigma; the state is the vector
(#coordinates with s above q)_{q != s}; s is a source iff every entry is >= 4.
Python standard library only; exact integers; Fraction for the Burnside average.
"""
import itertools, math, sys
from fractions import Fraction
from collections import Counter

K = 7


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def class_size(part):
    n = sum(part)
    c = Counter(part)
    den = 1
    for k, m in c.items():
        den *= k ** m * math.factorial(m)
    return math.factorial(n) // den


def perm_from_partition(part):
    """permutation (tuple, g[x] = image of x) with the given cycle type"""
    n = sum(part)
    g = list(range(n))
    start = 0
    for L in part:
        cyc = list(range(start, start + L))
        for i in range(L):
            g[cyc[i]] = cyc[(i + 1) % L]
        start += L
    return tuple(g)


def relabel(g, order):
    """order = tuple of labels lowest->highest; relabelling replaces label j by g(j)"""
    return tuple(g[j] for j in order)


def above(order, a, b):
    """a above b iff a appears after b in the order (lowest->highest)"""
    return order.index(a) > order.index(b)


def burnside(t):
    P = list(itertools.permutations(range(t)))
    nP = len(P)
    tot_fix = 0
    tot_fix_ns = 0
    order_G = math.factorial(t) * math.factorial(K)
    check_size = 0
    for gpart in partitions(t):
        g = perm_from_partition(gpart)
        gsize = class_size(gpart)
        # orbit of x under <g>: list g^j.x
        def gpow_orbit(x, L):
            seq = [x]
            for _ in range(L - 1):
                seq.append(relabel(g, seq[-1]))
            return seq
        for spart in partitions(K):
            ssize = class_size(spart)
            check_size += gsize * ssize
            # admissible x per cycle length L: g^L.x == x
            adm = {}
            for L in set(spart):
                ok = []
                for x in P:
                    seq = gpow_orbit(x, L)
                    if relabel(g, seq[-1]) == x:
                        ok.append(seq)
                adm[L] = ok
            fix = 1
            for L in spart:
                fix *= len(adm[L])
            fix_src = 0
            if fix:
                for s in range(t):
                    others = [q for q in range(t) if q != s]
                    # contribution vectors per cycle length
                    contrib = {}
                    for L in set(spart):
                        cnt = Counter()
                        for seq in adm[L]:
                            vec = tuple(sum(1 for o in seq if above(o, s, q)) for q in others)
                            cnt[vec] += 1
                        contrib[L] = cnt
                    dp = Counter({tuple(0 for _ in others): 1})
                    for L in spart:
                        nd = Counter()
                        for st, w in dp.items():
                            for vec, m in contrib[L].items():
                                nd[tuple(a + b for a, b in zip(st, vec))] += w * m
                        dp = nd
                    fs = sum(w for st, w in dp.items() if all(v >= 4 for v in st))
                    if g[s] != s and fs != 0:
                        raise SystemExit("non-fixed source with fixed points: impossible")
                    fix_src += fs
            tot_fix += gsize * ssize * fix
            tot_fix_ns += gsize * ssize * (fix - fix_src)
    assert check_size == order_G
    a = Fraction(tot_fix, order_G)
    b = Fraction(tot_fix_ns, order_G)
    assert a.denominator == 1 and b.denominator == 1
    return int(a), int(b)


def labelled_ns_dp(t):
    """labelled no-source count: (t!)^7 - t * #(point 0 is a source), DP over coordinates"""
    P = list(itertools.permutations(range(t)))
    vecs = Counter()
    for o in P:
        pos = {lab: i for i, lab in enumerate(o)}
        vecs[tuple(1 if pos[0] > pos[q] else 0 for q in range(1, t))] += 1
    dp = Counter({tuple([0] * (t - 1)): 1})
    for _ in range(K):
        nd = Counter()
        for st, w in dp.items():
            for v, m in vecs.items():
                nd[tuple(a + b for a, b in zip(st, v))] += w * m
        dp = nd
    src0 = sum(w for st, w in dp.items() if min(st) >= 4)
    total = len(P) ** K
    return total, src0, total - t * src0


if __name__ == "__main__":
    ts = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    for t in ts:
        total, src0, lab_ns = labelled_ns_dp(t)
        print(f"t={t} labelled_total={total} labelled_point0_source={src0} labelled_no_source={lab_ns}", flush=True)
        a, b = burnside(t)
        print(f"t={t} burnside_all_orbits={a} burnside_no_source_orbits={b}", flush=True)
