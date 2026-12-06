#!/usr/bin/env python3
"""verify.py -- second program. Independent verifier of the certificates written by certify.py.
Stdlib only; no LP solver; exact integers / fractions.  For every canonical instance listed by fpenum.c:
  - re-checks the instance itself: N distinct rows, each a cut set (>= 2 items, at most one per block),
    1 <= c_j <= |G_j| - 1, x = M^{-1}(c - theta) recomputed by Cramer's rule with integer Bareiss determinants
    (a different method from certify.py), x in (0,1)^N, strictly increasing with position inside blocks;
  - LAW: every L is a top-segment set (checked directly), satisfies every cap (T rows: c_j; extra rows for N = 5:
    every cut set E with cap ceil(x(E) + theta), enumerated here), weights > 0, sum 1, marginals exactly x;
  - SEP: y . (1_L, 1) <= 0 for every L in Y (Y enumerated here) and y . (x, 1) > 0 (a verified failure).
  - coverage: every instance of INSTFILE has its certificate(s); N = 5 instances either have one "E all" LAW or a
    certificate for every single cut set E.
usage: verify.py SIZES THP THQ INSTFILE CERTFILE
"""
import sys
from fractions import Fraction as Fr


def bareiss(m):
    a = [row[:] for row in m]
    n = len(a); sign = 1; prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            r = next((i for i in range(k + 1, n) if a[i][k] != 0), None)
            if r is None:
                return 0
            a[k], a[r] = a[r], a[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                assert num % prev == 0
                a[i][j] = num // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def main():
    sizes = [int(a) for a in sys.argv[1].split(',')]
    blk, pos = [], []
    for b, sz in enumerate(sizes):
        for m in range(sz):
            blk.append(b); pos.append(m)
    N = len(blk)
    p, q = int(sys.argv[2]), int(sys.argv[3]); theta = Fr(p, q)
    succ = [(e, f) for e in range(N) for f in range(N) if blk[e] == blk[f] and pos[f] == pos[e] + 1]

    def is_cut(m):
        it = [e for e in range(N) if m >> e & 1]
        return len(it) >= 2 and len({blk[e] for e in it}) == len(it)
    cuts = [m for m in range(1 << N) if is_cut(m)]

    def is_top(L):
        return all(not (L >> e & 1) or (L >> f & 1) for e, f in succ)
    tops = [L for L in range(1 << N) if is_top(L)]
    pc = lambda v: bin(v).count('1')

    inst = []
    trailer = None
    for l in open(sys.argv[4]):
        if l.startswith('I '):
            parts = l[2:].split('|')
            inst.append((tuple(int(a) for a in parts[0].split()), tuple(int(a) for a in parts[1].split())))
        elif l.startswith('# nonsingular_rowsets'):
            trailer = l.split()
    assert trailer is not None, 'instance file incomplete'
    canon = int(trailer[trailer.index('canonical') + 1])
    assert canon == len(inst), 'canonical count mismatch'
    assert int(trailer[trailer.index('orbit_sum') + 1]) == int(trailer[trailer.index('valid_labelled') + 1])

    certs = {}
    for l in open(sys.argv[5]):
        if not l.startswith('I '):
            continue
        parts = l[2:].split('|')
        key = (tuple(int(a) for a in parts[0].split()), tuple(int(a) for a in parts[1].split()))
        e_part = parts[2].split()  # ['E', 'all'|'-'|int]
        body = parts[3].split()
        certs.setdefault(key, []).append((e_part[1], body[0], body[1:]))

    ok_inst = 0; bad = 0; sep_verified = 0; minw = None
    for masks, c in inst:
        assert len(set(masks)) == N and all(is_cut(m) for m in masks)
        assert all(1 <= c[j] <= pc(masks[j]) - 1 for j in range(N))
        M = [[(masks[i] >> j) & 1 for j in range(N)] for i in range(N)]
        d = bareiss(M)
        assert d != 0
        bvec = [q * cj - p for cj in c]
        x = []
        for e in range(N):
            Me = [[(bvec[i] if j == e else M[i][j]) for j in range(N)] for i in range(N)]
            x.append(Fr(bareiss(Me), q * d))
        assert all(0 < v < 1 for v in x), 'domain'
        assert all(x[e] < x[f] for e, f in succ), 'monotone'
        rows_T = list(zip(masks, c))
        extra = []
        if N < 6:
            for E in cuts:
                s = sum(x[e] for e in range(N) if E >> e & 1) + theta
                cap = s.numerator // s.denominator + (1 if s.denominator != 1 else 0)
                extra.append((E, cap))
        cl = certs.get((masks, c), [])
        assert cl, 'missing certificate'

        def check_law(items, rows):
            lam = {}
            for it in items:
                L, w = it.split(':'); L = int(L); w = Fr(w)
                assert w > 0 and is_top(L) and L not in lam
                assert all(pc(L & G) <= cap for G, cap in rows)
                lam[L] = w
            assert sum(lam.values()) == 1
            for e in range(N):
                assert sum(w for L, w in lam.items() if L >> e & 1) == x[e], 'marginal'
            return len(lam)

        def check_sep(yv, rows):
            y = [Fr(v) for v in yv]
            Y = [L for L in tops if all(pc(L & G) <= cap for G, cap in rows)]
            assert all(sum(y[e] for e in range(N) if L >> e & 1) + y[N] <= 0 for L in Y)
            assert sum(y[e] * x[e] for e in range(N)) + y[N] > 0
            return True

        if N == 6:
            assert len(cl) == 1
            tagE, kind, body = cl[0]
            if kind == 'LAW':
                check_law(body, rows_T); ok_inst += 1
            else:
                check_sep(body, rows_T); sep_verified += 1; bad += 1
        else:
            alls = [t for t in cl if t[0] == 'all']
            if alls and alls[0][1] == 'LAW':
                check_law(alls[0][2], rows_T + extra); ok_inst += 1
            else:
                singles = {int(t[0]): t for t in cl if t[0] != 'all'}
                assert set(singles) == {E for E, _ in extra}, 'single-E coverage'
                allok = True
                for E, cap in extra:
                    _, kind, body = singles[E]
                    if kind == 'LAW':
                        check_law(body, rows_T + [(E, cap)])
                    else:
                        check_sep(body, rows_T + [(E, cap)]); sep_verified += 1; allok = False
                if allok:
                    ok_inst += 1
                else:
                    bad += 1
    print('verify structure %s theta %s instances %d verified_in_conv %d verified_not_in_conv %d (separating vectors checked %d)' %
          (sys.argv[1], theta, len(inst), ok_inst, bad, sep_verified))


if __name__ == '__main__':
    main()
