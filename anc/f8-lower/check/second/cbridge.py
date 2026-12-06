#!/usr/bin/env python3
"""cbridge.py -- second program. Exact decision of C(t, tau) through a piecewise form of Lemma C
(written from the statement only; the piecewise reduction is explained in the lines below).
For every case (N_I, multiset (N_j)) with N_I >= 1, (N_j) nonempty, N_I + sum N_j <= t, every tuple q
(1 <= q_j <= N_j), every closed piece [b_l, b_{l+1}] of {0,1} u {q_j/(N_j+1)}: the exact minimum of
P_{q,l}(g) = (tau-g)^2/N_I - sum_j e(N_j,q_j,g) (endpoints; stationary point if leading coefficient > 0 and
interior).  PASS iff every piece minimum is > 0.  A piece with value <= 0 at a point g < 1 is a genuine
failure of C(t, tau) (sum_j e(N_j,q_j,g) <= sum_j Estar(N_j,g)).  Also an independent grid pre-screen of
C(t, tau) from the definition of Estar at g = a/G (exact fractions), and a bisection for the threshold.
usage: cbridge.py t tau_num tau_den [grid]
"""
import sys
from fractions import Fraction as Fr


def multisets(maxsum, maxpart=None):
    # non-increasing lists of positive integers with sum <= maxsum (nonempty)
    if maxpart is None:
        maxpart = maxsum
    out = []
    for first in range(min(maxsum, maxpart), 0, -1):
        out.append([first])
        for rest in multisets(maxsum - first, first):
            out.append([first] + rest)
    return out


def cases(t):
    cs = []
    for NI in range(1, t):
        for ms in multisets(t - NI):
            cs.append((NI, tuple(ms)))
    return cs


def e_poly(N, q, left):
    # coefficients (a0,a1,a2) of e(N,q,g) on a piece left (constant) or right (quadratic) of q/(N+1)
    if left:
        return (Fr(N, 2 * (N + 1)), Fr(0), Fr(0))
    r = N + 1 - q
    # (1 - g^2/q - (1-g)^2/r)/2 = (1 - 1/r)/2 + (1/r) g + (-1/q - 1/r)/2 g^2
    return ((1 - Fr(1, r)) / 2, Fr(1, r), (-Fr(1, q) - Fr(1, r)) / 2)


def e_val(N, q, g):
    if g < Fr(q, N + 1):
        return Fr(N, 2 * (N + 1))
    r = N + 1 - q
    return (1 - g * g / q - (1 - g) ** 2 / r) / 2


def estar(N, g):
    return max(e_val(N, q, g) for q in range(1, N + 1))


def tuples(Ns):
    if not Ns:
        return [()]
    return [(q,) + rest for q in range(1, Ns[0] + 1) for rest in tuples(Ns[1:])]


def check(t, tau, verbose=False):
    npairs = 0; fails = []; least = None; where = None
    # continuity of e(N,q,.) at q/(N+1)
    for N in range(1, t + 1):
        for q in range(1, N + 1):
            b = Fr(q, N + 1)
            lp = e_poly(N, q, True); rp = e_poly(N, q, False)
            assert lp[0] == rp[0] + rp[1] * b + rp[2] * b * b
    for NI, Ns in cases(t):
        for qs in tuples(Ns):
            bps = sorted({Fr(0), Fr(1)} | {Fr(q, N + 1) for q, N in zip(qs, Ns)})
            for l in range(len(bps) - 1):
                lo, hi = bps[l], bps[l + 1]
                npairs += 1
                a0 = tau * tau / NI; a1 = -2 * tau / NI; a2 = Fr(1, NI)
                for q, N in zip(qs, Ns):
                    left = hi <= Fr(q, N + 1)
                    c0, c1, c2 = e_poly(N, q, left)
                    a0 -= c0; a1 -= c1; a2 -= c2
                P = lambda g: a0 + a1 * g + a2 * g * g
                cands = [lo, hi]
                if a2 > 0:
                    s = -a1 / (2 * a2)
                    if lo < s < hi:
                        cands.append(s)
                # sanity: polynomial equals the definition at the candidates and the midpoint
                mid = (lo + hi) / 2
                for g in cands + [mid]:
                    direct = (tau - g) ** 2 / NI - sum(e_val(N, q, g) for q, N in zip(qs, Ns))
                    assert direct == P(g)
                m, gm = min((P(g), g) for g in cands)
                if least is None or m < least:
                    least, where = m, (NI, Ns, qs, gm)
                if m <= 0:
                    # genuine failure point below 1?
                    # genuine: P <= 0 at a candidate g < 1, or P(1) < 0 strictly (then P < 0 just left of 1 by continuity)
                    gen = [g for g in cands if P(g) <= 0 and g < 1] or ([hi] if hi == 1 and P(hi) < 0 else [])
                    fails.append((NI, Ns, qs, gm, m, bool(gen)))
    return len(cases(t)), npairs, fails, least, where


def grid(t, tau, G):
    worst = None
    for NI, Ns in cases(t):
        for a in range(G):
            g = Fr(a, G)
            v = (tau - g) ** 2 / NI - sum(estar(N, g) for N in Ns)
            if worst is None or v < worst[0]:
                worst = (v, NI, Ns, g)
    return worst


def main():
    t = int(sys.argv[1]); tau = Fr(int(sys.argv[2]), int(sys.argv[3]))
    G = int(sys.argv[4]) if len(sys.argv) > 4 else 400
    nc, npairs, fails, least, where = check(t, tau)
    genuine = [f for f in fails if f[5]]
    print('C(%d, %s): cases %d, (tuple, piece) pairs %d, failing pieces %d (genuine, at some g < 1: %d)' %
          (t, tau, nc, npairs, len(fails), len(genuine)))
    print('  least closed-piece minimum %s at N_I=%d (N_j)=%s q=%s g=%s' % (least, where[0], where[1], where[2], where[3]))
    for f in genuine[:5]:
        print('  genuine failure: N_I=%d (N_j)=%s q=%s g=%s value %s' % f[:5])
    w = grid(t, tau, G)
    print('  grid pre-screen (definition of Estar, g = a/%d): least value %s at N_I=%d (N_j)=%s g=%s -> %s' %
          (G, w[0], w[1], w[2], w[3], 'positive' if w[0] > 0 else 'NONPOSITIVE (a direct failure witness of C at this g < 1)'))
    print('  RESULT C(%d, %s) %s' % (t, tau, 'HOLDS' if not fails else ('FAILS (genuine)' if genuine else 'piece check fails only at g = 1')))


if __name__ == '__main__':
    main()
