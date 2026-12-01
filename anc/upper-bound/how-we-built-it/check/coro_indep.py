#!/usr/bin/env python3
"""coro_indep.py -- independent check of the corollary's reduction (Fidler 2011, Lemma 1, the 2-product).

Written by lens coro-indep of run 2026-11-30-2246 (repair folder 2026-12-01-0102) from the definitions only
(Fidler 2011, Section 1 and Section 2: k-majority tournament, dominating set, Lemma 1, Definition 1, Eq. (1))
and the claim sentence.  No other check program was opened.  Python standard library only.

For a k-majority tournament T given by 2k-1 lists L_1..L_{2k-1} on V = {0..n-1}:
  (1) build the 2-product lists (v* = n+v inserted directly below v in every list), form the (k, 2k-1)-ABMT
      (A,B) = (V, V*) on them (u in A, w in B: (u,w) edge iff u beats w in >= k lists, else (w,u)), and check
      its edges are exactly those of Lemma 1:
        (u,v*) edge iff (u,v) in E(T)  for u != v;   (v,v*) edge;   (u*,v) edge iff (u,v) in E(T) for u != v.
  (2) for EVERY subset C of V with C -> V* in the ABMT: C is a dominating set of T;
      for EVERY subset D of V* with D -> V: the sources of D form a dominating set of T.
      (Also recorded, not asserted: whether "C -> V*" is EQUIVALENT to "C dominates T", and whether "D -> V"
      is equivalent to "every vertex of V has an in-neighbour in sources(D)".)
  (3) at least one alternative of the theorem exists: some C, |C| <= C(2k-1,k), C -> V*, or some D,
      |D| <= C(2k-1,k-1), D -> V; the projected set (C itself, or sources(D)) of the smallest witness has size
      <= C(2k-1,k) and is re-checked as a dominating set of T straight from the lists.
  Negative controls (wrong products) must make some check fail:
      above : v* inserted directly ABOVE v in every list
      lower : the product of (1), then in the LAST list u* (u = vertex 0) moved one step lower (swap with next)
      bottom: all copies appended at the bottom of every list (in the order of that list)
      top   : all copies prepended at the top of every list (in the order of that list)

Usage:
  coro_indep.py exhaust K NMAX [--nmin N] [--part I NPARTS]   P_1 = identity, P_2..P_{2k-1} all multisets of permutations
  coro_indep.py random K N SAMPLES SEED          L_1 = identity, others uniform random permutations
  coro_indep.py negctl K NMAX                    exhaustive population, every negative control
"""
import sys, time, itertools, random
from math import comb


def T_edges(lists, n, k):
    """out-neighbour masks of the k-majority tournament, computed straight from positions."""
    pos = [[0] * n for _ in lists]
    for li, L in enumerate(lists):
        for i, x in enumerate(L):
            pos[li][x] = i
    out = [0] * n
    E = [[False] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u != v:
                c = sum(1 for p in pos if p[u] < p[v])
                if c >= k:
                    out[u] |= 1 << v
                    E[u][v] = True
    return out, E


def product_lists(lists, n, mode):
    P = []
    for li, L in enumerate(lists):
        if mode == 'below' or mode == 'lower':
            Q = []
            for x in L:
                Q.append(x); Q.append(n + x)
        elif mode == 'above':
            Q = []
            for x in L:
                Q.append(n + x); Q.append(x)
        elif mode == 'bottom':
            Q = list(L) + [n + x for x in L]
        elif mode == 'top':
            Q = [n + x for x in L] + list(L)
        else:
            raise ValueError(mode)
        P.append(Q)
    if mode == 'lower':
        Q = P[-1]
        i = Q.index(n + 0)
        if i + 1 < len(Q):
            Q[i], Q[i + 1] = Q[i + 1], Q[i]
    return P


def abmt_edges(P, n, t):
    """(t, m)-ABMT given by (A,B) = (V, V*) and lists P.  a2b[u] = mask of v with (u, v*) an edge;
    b2a[v] = mask of u with (v*, u) an edge."""
    N = 2 * n
    pos = [[0] * N for _ in P]
    for li, Q in enumerate(P):
        assert sorted(Q) == list(range(N)), "product list is not a permutation"
        for i, x in enumerate(Q):
            pos[li][x] = i
    a2b = [0] * n
    b2a = [0] * n
    for u in range(n):
        for v in range(n):
            c = sum(1 for p in pos if p[u] < p[n + v])
            if c >= t:
                a2b[u] |= 1 << v
            else:
                b2a[v] |= 1 << u
    return a2b, b2a


def is_dominating_direct(S, lists, n, k):
    """S (list of vertices) dominates T: every v not in S has u in S preceding v in >= k lists."""
    pos = [{x: i for i, x in enumerate(L)} for L in lists]
    for v in range(n):
        if v in S:
            continue
        if not any(sum(1 for p in pos if p[u] < p[v]) >= k for u in S):
            return False
    return True


def check_instance(lists, n, k, mode, stats):
    """Returns tuple of failure flags (f1, f2, f3)."""
    m = 2 * k - 1
    bound_A = comb(m, k)
    bound_B = comb(m, k - 1)
    outT, E = T_edges(lists, n, k)
    P = product_lists(lists, n, mode)
    a2b, b2a = abmt_edges(P, n, k)
    full = (1 << n) - 1
    # (1) edges exactly as in Lemma 1
    f1 = False
    for u in range(n):
        for v in range(n):
            if u == v:
                exp_uvs = True                     # (v, v*) is an edge
            else:
                exp_uvs = E[u][v]                  # (u, v*) iff (u, v)
            got_uvs = bool(a2b[u] >> v & 1)
            got_vsu = bool(b2a[v] >> u & 1)
            if got_uvs != exp_uvs or got_vsu == got_uvs:
                f1 = True
            if u != v:
                # (u*, v) iff (u, v)
                if bool(b2a[u] >> v & 1) != E[u][v]:
                    f1 = True
    # (2) all subsets, bitmask DP
    size = 1 << n
    covA = [0] * size; covB = [0] * size; openT = [0] * size
    f2 = False
    minA = None; minB = None; witA = None; witB = None
    eqA = True; eqB = True
    for S in range(1, size):
        low = S & -S
        x = low.bit_length() - 1
        R = S ^ low
        covA[S] = covA[R] | a2b[x]
        covB[S] = covB[R] | b2a[x]
        openT[S] = openT[R] | outT[x]
        domT = (openT[S] | S) == full
        cA = covA[S] == full
        cB = covB[S] == full
        if cA and not domT:
            f2 = True
        if cB and not domT:
            f2 = True
        if cA != domT:
            eqA = False
        if cB != (openT[S] == full):
            eqB = False
        pc = bin(S).count('1')
        if cA and (minA is None or pc < minA):
            minA = pc; witA = S
        if cB and (minB is None or pc < minB):
            minB = pc; witB = S
    # (3) one alternative exists within the theorem's bounds; projected set checked directly
    f3 = False
    okA = minA is not None and minA <= bound_A
    okB = minB is not None and minB <= bound_B
    if not (okA or okB):
        f3 = True
    else:
        W = witA if okA else witB
        Sproj = [v for v in range(n) if W >> v & 1]
        if len(Sproj) > bound_A or not is_dominating_direct(Sproj, lists, n, k):
            f3 = True
    if not eqA: stats['notequivA'] += 1
    if not eqB: stats['notequivB'] += 1
    stats['hist'][(minA, minB)] = stats['hist'].get((minA, minB), 0) + 1
    return f1, f2, f3


def new_stats():
    return {'inst': 0, 'f1': 0, 'f2': 0, 'f3': 0, 'notequivA': 0, 'notequivB': 0, 'hist': {}, 'first_fail': None}


def run_one(lists, n, k, mode, st):
    st['inst'] += 1
    f = check_instance(lists, n, k, mode, st)
    for name, flag in zip(('f1', 'f2', 'f3'), f):
        if flag:
            st[name] += 1
    if any(f) and st['first_fail'] is None:
        st['first_fail'] = (f, [list(L) for L in lists])


def gen_exhaust(n, k):
    m = 2 * k - 1
    ident = tuple(range(n))
    perms = list(itertools.permutations(range(n)))
    for rest in itertools.combinations_with_replacement(perms, m - 1):
        yield (ident,) + rest


def report(tag, n, k, mode, st, t0, c0):
    print("%s k=%d n=%d mode=%s instances=%d fail1=%d fail2=%d fail3=%d notequivA=%d notequivB=%d wall=%.2fs cpu=%.2fs"
          % (tag, k, n, mode, st['inst'], st['f1'], st['f2'], st['f3'], st['notequivA'], st['notequivB'],
             time.perf_counter() - t0, time.process_time() - c0))
    h = ' '.join('(minC=%s,minD=%s):%d' % (a, b, c) for (a, b), c in
                 sorted(st['hist'].items(), key=lambda kv: (kv[0][0] or 99, kv[0][1] or 99)))
    print("   hist " + h)
    if st['first_fail'] is not None:
        print("   first failing instance: flags=%s lists=%s" % st['first_fail'])
    sys.stdout.flush()


def main():
    a = sys.argv[1:]
    cmd = a[0]
    T0 = time.perf_counter(); C0 = time.process_time()
    tot_fail = 0
    if cmd == 'exhaust':
        k = int(a[1]); nmax = int(a[2])
        nmin = int(a[a.index('--nmin') + 1]) if '--nmin' in a else 1
        part, nparts = (int(a[a.index('--part') + 1]), int(a[a.index('--part') + 2])) if '--part' in a else (0, 1)
        if nparts > 1:
            print("part %d of %d (multisets with index = %d mod %d)" % (part, nparts, part, nparts))
        print("exhaust k=%d m=%d t=%d n=%d..%d bounds C(m,k)=%d C(m,k-1)=%d" %
              (k, 2 * k - 1, k, nmin, nmax, comb(2 * k - 1, k), comb(2 * k - 1, k - 1)))
        for n in range(nmin, nmax + 1):
            st = new_stats(); t0 = time.perf_counter(); c0 = time.process_time()
            for idx, lists in enumerate(gen_exhaust(n, k)):
                if idx % nparts == part:
                    run_one(lists, n, k, 'below', st)
            report('EXH', n, k, 'below', st, t0, c0)
            tot_fail += st['f1'] + st['f2'] + st['f3']
        print("TOTAL failures (checks 1-3, correct product) = %d" % tot_fail)
    elif cmd == 'random':
        k = int(a[1]); n = int(a[2]); S = int(a[3]); seed = int(a[4])
        rng = random.Random(seed)
        st = new_stats(); t0 = time.perf_counter(); c0 = time.process_time()
        for _ in range(S):
            lists = [tuple(range(n))]
            for _ in range(2 * k - 2):
                p = list(range(n)); rng.shuffle(p); lists.append(tuple(p))
            run_one(lists, n, k, 'below', st)
        report('RND seed=%d' % seed, n, k, 'below', st, t0, c0)
        tot_fail = st['f1'] + st['f2'] + st['f3']
        print("TOTAL failures (checks 1-3, correct product) = %d" % tot_fail)
    elif cmd == 'negctl':
        k = int(a[1]); nmax = int(a[2])
        for mode in ('above', 'lower', 'bottom', 'top'):
            agg = [0, 0, 0, 0]
            for n in range(1, nmax + 1):
                st = new_stats(); t0 = time.perf_counter(); c0 = time.process_time()
                for lists in gen_exhaust(n, k):
                    run_one(lists, n, k, mode, st)
                report('NEG', n, k, mode, st, t0, c0)
                agg[0] += st['inst']; agg[1] += st['f1']; agg[2] += st['f2']; agg[3] += st['f3']
            print("NEG-SUMMARY k=%d mode=%s instances=%d fail1=%d fail2=%d fail3=%d -> %s" %
                  (k, mode, agg[0], agg[1], agg[2], agg[3],
                   'control DETECTED (some check fails)' if sum(agg[1:]) else 'control NOT detected'))
    else:
        raise SystemExit(__doc__)
    print("done wall=%.2fs cpu=%.2fs" % (time.perf_counter() - T0, time.process_time() - C0))


if __name__ == '__main__':
    main()
