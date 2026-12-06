#!/usr/bin/env python3
"""certify.py -- second program. For every canonical FP*(N, theta) instance produced by fpenum.c, decide exactly
whether x lies in conv(Y_c) and write a certificate: an explicit law (LAW) or a separating vector (SEP).
Stdlib only (fractions). Exact two-phase simplex (phase I only, Bland's rule) on
   sum_L lam_L 1_L = x,  sum_L lam_L = 1,  lam >= 0,   L ranging over Y_c.
Y_c = top-segment sets L (in each block, L meets the block in a set of the form {positions >= m}) with
|L cap G| <= cap(G) for every row G.  Rows: the N tight rows T with caps c (statement), plus, when N < 6,
the extra rows: for N = 5 one further cut set E with cap ceil(x(E) + theta). Mode for N = 5:
first ALL cut sets E (|E| >= 2) simultaneously (stronger; if it holds, every single choice holds); for an
instance where the simultaneous system fails, every single E separately.
usage: certify.py SIZES THP THQ INSTFILE CERTFILE
"""
import sys
from fractions import Fraction as Fr
from math import ceil, floor


def parse_struct(s):
    sizes = [int(a) for a in s.split(',')]
    blk, pos = [], []
    for b, sz in enumerate(sizes):
        for m in range(sz):
            blk.append(b); pos.append(m)
    return sizes, blk, pos


def cut_sets(N, blk):
    out = []
    for m in range(1 << N):
        items = [e for e in range(N) if m >> e & 1]
        if len(items) < 2:
            continue
        if len({blk[e] for e in items}) != len(items):
            continue
        out.append(m)
    return out


def top_segments(sizes):
    # all L (bitmask) that meet each block in a top segment
    Ls = [0]
    start = 0
    for sz in sizes:
        opts = [0]
        for m in range(sz):  # L cap block = positions m..sz-1
            mask = 0
            for p in range(m, sz):
                mask |= 1 << (start + p)
            opts.append(mask)
        Ls = [a | o for a in Ls for o in opts]
        start += sz
    return Ls


def solve_x(N, masks, c, theta):
    # Gaussian elimination in Fractions: M x = c - theta
    A = [[Fr((masks[i] >> j) & 1) for j in range(N)] + [Fr(c[i]) - theta] for i in range(N)]
    for k in range(N):
        p = next((i for i in range(k, N) if A[i][k] != 0), None)
        if p is None:
            return None
        A[k], A[p] = A[p], A[k]
        pv = A[k][k]
        A[k] = [v / pv for v in A[k]]
        for i in range(N):
            if i != k and A[i][k] != 0:
                f = A[i][k]
                A[i] = [a - f * b for a, b in zip(A[i], A[k])]
    return [A[i][N] for i in range(N)]


def phase1(cols, b):
    """cols: list of column vectors (length m) with entries Fractions; b: rhs >= 0.
    returns ('LAW', {j: lam_j}) or ('SEP', y) with y.col <= 0 for all cols and y.b > 0."""
    m, n = len(b), len(cols)
    T = [[cols[j][i] for j in range(n)] + [Fr(1) if k == i else Fr(0) for k in range(m)] + [b[i]] for i in range(m)]
    basis = [n + i for i in range(m)]
    W = n + m
    d = [-sum(T[i][j] for i in range(m)) for j in range(n)] + [Fr(0)] * m  # reduced costs (phase I: min sum art)
    while True:
        ent = next((j for j in range(W) if d[j] < 0), None)
        if ent is None:
            break
        best, row = None, None
        for i in range(m):
            if T[i][ent] > 0:
                r = T[i][W] / T[i][ent]
                if best is None or r < best or (r == best and basis[i] < basis[row]):
                    best, row = r, i
        if row is None:
            raise RuntimeError('unbounded phase I (impossible)')
        pv = T[row][ent]
        T[row] = [v / pv for v in T[row]]
        for i in range(m):
            if i != row and T[i][ent] != 0:
                f = T[i][ent]
                T[i] = [a - f * bb for a, bb in zip(T[i], T[row])]
        f = d[ent]
        d = [a - f * bb for a, bb in zip(d, T[row][:W])]
        basis[row] = ent
    w = sum(T[i][W] for i in range(m) if basis[i] >= n)
    if w == 0:
        lam = {}
        for i in range(m):
            if basis[i] < n and T[i][W] != 0:
                lam[basis[i]] = T[i][W]
        return 'LAW', lam
    y = [1 - d[n + i] for i in range(m)]
    return 'SEP', y


def decide(N, sizes, rows_caps, x):
    Ls = top_segments(sizes)
    Y = [L for L in Ls if all(bin(L & G).count('1') <= cap for G, cap in rows_caps)]
    cols = [[Fr((L >> e) & 1) for e in range(N)] + [Fr(1)] for L in Y]
    b = list(x) + [Fr(1)]
    kind, data = phase1(cols, b)
    if kind == 'LAW':
        law = [(Y[j], v) for j, v in sorted(data.items())]
        return 'LAW', law, len(Y)
    return 'SEP', data, len(Y)


def fmt(v):
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def main():
    sizes, blk, pos = parse_struct(sys.argv[1])
    N = len(blk)
    theta = Fr(int(sys.argv[2]), int(sys.argv[3]))
    inst = [l for l in open(sys.argv[4]) if l.startswith('I ')]
    out = open(sys.argv[5], 'w')
    allE = cut_sets(N, blk)
    nlaw = nsep = nE = nEsep = 0
    minmargin = None
    for line in inst:
        parts = line[2:].split('|')
        masks = [int(a) for a in parts[0].split()]
        c = [int(a) for a in parts[1].split()]
        QD = int(parts[2])
        nums = [int(a) for a in parts[3].split()]
        x = solve_x(N, masks, c, theta)
        assert x is not None, 'singular'
        assert x == [Fr(n_, QD) for n_ in nums], 'x mismatch with enumerator'
        assert all(0 < v < 1 for v in x)
        for e in range(N):
            for f in range(N):
                if blk[e] == blk[f] and pos[f] == pos[e] + 1:
                    assert x[e] < x[f]
        rc = list(zip(masks, c))
        tag = 'I ' + ' '.join(map(str, masks)) + ' | ' + ' '.join(map(str, c))
        if N == 6:
            kind, data, ny = decide(N, sizes, rc, x)
            if kind == 'LAW':
                nlaw += 1
                out.write(tag + ' | E - | LAW ' + ' '.join('%d:%s' % (L, fmt(v)) for L, v in data) + '\n')
            else:
                nsep += 1
                out.write(tag + ' | E - | SEP ' + ' '.join(fmt(v) for v in data) + '\n')
        else:
            extra = []
            for E in allE:
                xs = sum(x[e] for e in range(N) if E >> e & 1)
                cap = ceil(xs + theta)
                extra.append((E, cap))
            kind, data, ny = decide(N, sizes, rc + extra, x)
            if kind == 'LAW':
                nlaw += 1
                out.write(tag + ' | E all | LAW ' + ' '.join('%d:%s' % (L, fmt(v)) for L, v in data) + '\n')
            else:
                # simultaneous system fails: every single E separately
                anysep = False
                for E, cap in extra:
                    nE += 1
                    k2, d2, _ = decide(N, sizes, rc + [(E, cap)], x)
                    if k2 == 'LAW':
                        out.write(tag + ' | E %d | LAW ' % E + ' '.join('%d:%s' % (L, fmt(v)) for L, v in d2) + '\n')
                    else:
                        anysep = True; nEsep += 1
                        out.write(tag + ' | E %d | SEP ' % E + ' '.join(fmt(v) for v in d2) + '\n')
                if anysep:
                    nsep += 1
                else:
                    nlaw += 1
    out.write('# structure %s theta %s instances %d law %d sep %d single_E_checks %d single_E_sep %d\n' %
              (sys.argv[1], fmt(theta), len(inst), nlaw, nsep, nE, nEsep))
    out.close()
    print('certify structure %s theta %s instances %d in_conv %d not_in_conv %d single_E_checks %d single_E_sep %d' %
          (sys.argv[1], fmt(theta), len(inst), nlaw, nsep, nE, nEsep))


if __name__ == '__main__':
    main()
