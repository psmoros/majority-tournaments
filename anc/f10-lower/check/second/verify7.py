#!/usr/bin/env python3
"""verify7.py -- second program. Stdlib only (fractions); no LP solver, no floating point.
Re-checks every certificate line written by fp7.c for one block structure:
  - the instance: N distinct cut sets (>= 2 items, at most one per block), 1 <= c_j <= |G_j| - 1,
    x = M^{-1}(c - theta 1) recomputed here by Fraction Gauss-Jordan, 0 < x < 1, strictly increasing along chains;
  - the cap rows of the tested family: T rows (tag T); T rows plus EVERY further cut set E with |E| >= 2 and
    c*(E) = ceil(x(E) + theta) < |E| (tag A, the all-at-once family); T rows plus the named E (one or two) (tag E);
  - P certificate (membership): every set is a top-segment set obeying every cap, weights >= 0, total <= 1,
    coverage sum_L lambda_L 1_L >= x coordinatewise (then x is in the hull by trimming, PROOF.md Lemma 4.2);
  - D certificate (failure): w >= 0, w(L) <= 1 for EVERY allowed top-segment set (enumerated here), w . x > 1.
  - bookkeeping: with NX >= 1, an instance is covered iff it has an A line with P, or (no A pass) one line per
    eligible choice (every E for NX = 1, every pair E1 <= E2 for NX = 2), each with P (or D = verified failure).
usage: verify7.py SIZES THP THQ NX [--part W WID] CERTFILE [CERTFILE ...]   (--part: check the instances with index % W == WID, in order of appearance)
"""
import sys
from fractions import Fraction as Fr


def main():
    sizes = [int(a) for a in sys.argv[1].split(',')]
    blk, pos = [], []
    for b, sz in enumerate(sizes):
        for m in range(sz):
            blk.append(b); pos.append(m)
    N = len(blk)
    theta = Fr(int(sys.argv[2]), int(sys.argv[3]))
    NX = int(sys.argv[4])
    succ = [(e, f) for e in range(N) for f in range(N) if blk[e] == blk[f] and pos[f] == pos[e] + 1]
    pc = lambda v: bin(v).count('1')

    def is_cut(m):
        it = [e for e in range(N) if m >> e & 1]
        return len(it) >= 2 and len({blk[e] for e in it}) == len(it)

    def is_top(L):
        return all(not (L >> e & 1) or (L >> f & 1) for e, f in succ)
    cuts = [m for m in range(1 << N) if is_cut(m)]
    tops = [L for L in range(1 << N) if is_top(L)]

    def solve(masks, c):
        A = [[Fr((masks[i] >> j) & 1) for j in range(N)] + [Fr(c[i]) - theta] for i in range(N)]
        for k in range(N):
            r = next(i for i in range(k, N) if A[i][k] != 0)
            A[k], A[r] = A[r], A[k]
            pv = A[k][k]
            A[k] = [v / pv for v in A[k]]
            for i in range(N):
                if i != k and A[i][k] != 0:
                    f = A[i][k]
                    A[i] = [a - f * b for a, b in zip(A[i], A[k])]
        return [A[e][N] for e in range(N)]

    def ceil(q):
        return -((-q.numerator) // q.denominator)

    lines = {}
    order = []
    files = sys.argv[5:]; PW, PID = 1, 0
    if files and files[0] == '--part':
        PW, PID = int(files[1]), int(files[2]); files = files[3:]
    gidx = -1; lastkey = None
    for fn in files:
        for l in open(fn):
            if not l.startswith('I '):
                continue
            parts = l[2:].rstrip('\n').split('|')
            masks = tuple(int(a) for a in parts[0].split())
            c = tuple(int(a) for a in parts[1].split())
            tag = parts[2].split()
            cert = parts[3].split()
            key = (masks, c)
            if key != lastkey:
                gidx += 1; lastkey = key   # lines of one instance are consecutive in fp7's output
            if gidx % PW != PID:
                continue
            if key not in lines:
                lines[key] = []; order.append(key)
            lines[key].append((tag, cert))

    n_inst = n_pass = n_fail = 0; n_P = n_D = 0; n_cover_bad = 0
    for key in order:
        masks, c = key
        assert len(set(masks)) == N and all(is_cut(m) for m in masks), 'rows'
        assert all(1 <= c[j] <= pc(masks[j]) - 1 for j in range(N)), 'caps'
        x = solve(masks, c)
        for j in range(N):
            assert sum(x[e] for e in range(N) if masks[j] >> e & 1) == c[j] - theta
        assert all(0 < v < 1 for v in x), 'domain'
        assert all(x[e] < x[f] for e, f in succ), 'monotone'
        rowsT = list(zip(masks, c))
        elig = []
        for E in (cuts if NX > 0 else []):
            cs = ceil(sum(x[e] for e in range(N) if E >> e & 1) + theta)
            if cs < pc(E):
                elig.append((E, cs))
        ecap = dict(elig)
        results = {}
        for tag, cert in lines[key]:
            if tag[0] == 'T':
                rows = rowsT; ch = 'T'
            elif tag[0] == 'A':
                rows = rowsT + elig; ch = 'A'
            else:
                E1, E2 = int(tag[1]), int(tag[2])
                rows = rowsT + [(E1, ecap[E1])] + ([(E2, ecap[E2])] if E2 >= 0 else [])
                ch = (E1, E2)
            if cert[0] == 'P':
                den = int(cert[1]); assert den > 0
                lam = {}
                for it in cert[2:]:
                    L, w = it.split(':'); L = int(L); w = Fr(int(w), den)
                    assert w >= 0 and is_top(L) and L not in lam, 'law set'
                    assert all(pc(L & G) <= cap for G, cap in rows), 'law cap'
                    lam[L] = w
                assert sum(lam.values()) <= 1, 'total'
                for e in range(N):
                    assert sum(w for L, w in lam.items() if L >> e & 1) >= x[e], 'coverage'
                results[ch] = 'P'; n_P += 1
            elif cert[0] == 'D':
                dd = int(cert[1]); assert dd > 0
                w = [Fr(int(v), dd) for v in cert[2:]]
                assert len(w) == N and all(v >= 0 for v in w)
                Y = [L for L in tops if all(pc(L & G) <= cap for G, cap in rows)]
                assert all(sum(w[e] for e in range(N) if L >> e & 1) <= 1 for L in Y), 'dual feasibility'
                assert sum(w[e] * x[e] for e in range(N)) > 1, 'dual value'
                results[ch] = 'D'; n_D += 1
            else:
                results[ch] = 'U'
        n_inst += 1
        if NX == 0:
            ok = results.get('T') == 'P'
            bad = results.get('T') != 'P'
        else:
            if results.get('A') == 'P':
                ok = True; bad = False
            else:
                if not elig:
                    need = ['T'] if 'T' in results else ['A']
                    vals = [results.get(n, 'missing') for n in need]
                else:
                    E = [e for e, _ in elig]
                    if NX == 1:
                        need = [(a, -1) for a in E]
                    else:
                        need = [(E[i], E[j]) for i in range(len(E)) for j in range(i, len(E))]
                    vals = [results.get(n, 'missing') for n in need]
                if 'missing' in vals or 'U' in vals:
                    n_cover_bad += 1; ok = False; bad = False
                else:
                    ok = all(v == 'P' for v in vals); bad = not ok
        n_pass += ok; n_fail += bad
    print('verify7 part %d/%d structure %s theta=%s NX=%d instances_with_certificates %d passed %d verified_failures %d '
          'coverage_problems %d P_certs %d D_certs %d' % (PID, PW, sys.argv[1], theta, NX, n_inst, n_pass, n_fail, n_cover_bad, n_P, n_D))


if __name__ == '__main__':
    main()
