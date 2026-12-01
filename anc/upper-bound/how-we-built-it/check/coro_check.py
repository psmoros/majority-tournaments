"""coro_check.py -- lens binom-reprove (run 2026-11-30-2246, sibling folder 2026-11-30-2354).

Checks the corollary's reduction F(k) <= C(2k-1,k) (Fidler 2011, Lemma 1, 2-product; Eq. (1)) on small
k-majority tournaments, written from scratch in this lens (no other lens's code read or reused):
  1. T from 2k-1 lists (P_1 = identity, P_2.. all multisets of permutations, or a random sample);
  2. 2-product: v* inserted directly below v in every list; check that these lists realize Fidler's combinatorial
     2-product T* (u->v* iff u->v for u != v, v->v*, copies as in T), and that the (k,2k-1)-ABMT (V,V*) on them has
     exactly the V-V* edges of T*;
  3. run an independent Python implementation of the proof of Theorem B (scheme maxima by brute force) on the ABMT,
     asserting its steps, and take its output set;
  4. enumerate EVERY set the theorem's alternatives allow (C in V, |C| <= C(2k-1,k), C -> V*; or D in V*,
     |D| <= C(2k-1,k-1), D -> V), project each to V and check directly that it dominates T with size <= C(2k-1,k);
     also check that the algorithm's set is among them and that at least one exists.
usage: python coro_check.py k nmin nmax [sample_count seed]   (sample_count 0 = exhaustive)
"""
import sys, itertools, random, time
from math import comb


def beats(L, x, y):
    return L[x] < L[y]  # L = dict vertex -> position


def abmt_edge(t, lists, a, b):
    """True iff (a,b) is an edge (a in A, b in B) of the (t, len(lists))-ABMT; else (b,a)."""
    return sum(1 for L in lists if L[a] < L[b]) >= t


def dominates(t, lists, S, Y, S_is_A):
    for y in Y:
        ok = False
        for x in S:
            if S_is_A and abmt_edge(t, lists, x, y):
                ok = True; break
            if not S_is_A and not abmt_edge(t, lists, y, x):
                ok = True; break
        if not ok:
            return False
    return True


def subsets_upto(X, p):
    X = sorted(X)
    for r in range(0, min(p, len(X)) + 1):
        for c in itertools.combinations(X, r):
            yield frozenset(c)


def solve(t, lists, A, B):
    """Proof of Theorem B as an algorithm. Returns ('A', C) or ('B', D)."""
    m = len(lists)
    A, B = frozenset(A), frozenset(B)
    if not B:
        return 'A', frozenset()
    if not A:
        return 'B', frozenset()
    if t == 1:
        C = frozenset(min(A, key=lambda x: L[x]) for L in lists)
        assert len(C) <= m
        if dominates(t, lists, C, B, True):
            return 'A', C
        b = next(y for y in B if not dominates(t, lists, C, [y], True))
        assert all(L[b] < L[x] for L in lists for x in A)
        assert dominates(t, lists, [b], A, False)
        return 'B', frozenset([b])
    if t == m:
        D = frozenset(min(B, key=lambda x: L[x]) for L in lists)
        assert len(D) <= m
        if dominates(t, lists, D, A, False):
            return 'B', D
        a = next(y for y in A if not dominates(t, lists, D, [y], False))
        assert all(L[a] < L[x] for L in lists for x in B)
        assert dominates(t, lists, [a], B, True)
        return 'A', frozenset([a])
    V = A | B
    L1 = lists[0]
    order = sorted(V, key=lambda x: L1[x])
    idx = {x: i + 1 for i, x in enumerate(order)}
    n = len(V)
    a, b = comb(m - 1, t), comb(m - 1, t - 2)

    def feasA(d):
        for C in subsets_upto([x for x in A if idx[x] >= d], a):
            if dominates(t, lists, C, [y for y in B if idx[y] < d], True):
                return C
        return None

    def feasB(d):
        for D in subsets_upto([x for x in B if idx[x] >= d], b):
            if dominates(t, lists, D, [y for y in A if idx[y] < d], False):
                return D
        return None
    dA = max(d for d in range(1, n + 1) if feasA(d) is not None)
    dB = max(d for d in range(1, n + 1) if feasB(d) is not None)
    CA, DB = feasA(dA), feasB(dB)
    caseI = all(idx[y] < dA for y in B if idx[y] <= dB)
    caseII = all(idx[y] < dB for y in A if idx[y] <= dA)
    assert caseI or caseII
    inner = lists[1:]
    results = []
    if caseI:
        Ap = frozenset(x for x in A if idx[x] <= dB)
        Bp = frozenset(x for x in B if idx[x] > dB)
        for u in Ap:
            for w in Bp:
                assert L1[u] < L1[w]
                assert abmt_edge(t - 1, inner, u, w) == abmt_edge(t, lists, u, w)
        for D in subsets_upto(Bp, comb(m - 1, t - 2)):  # Lemma M_B
            assert not dominates(t, lists, D, Ap, False)
        side, S = solve(t - 1, inner, Ap, Bp)
        assert side == 'A' and S <= Ap and len(S) <= comb(m - 1, t - 1)
        assert dominates(t, lists, S, Bp, True)
        B1 = frozenset(y for y in B if idx[y] < dA)
        assert B <= B1 | Bp and dominates(t, lists, CA, B1, True)
        out = CA | S
        assert dominates(t, lists, out, B, True) and len(out) <= comb(m, t)
        results.append(('A', out))
    if caseII:
        App = frozenset(x for x in A if idx[x] > dA)
        Bpp = frozenset(x for x in B if idx[x] <= dA)
        for w in Bpp:
            for u in App:
                assert L1[w] < L1[u]
                # in H = (m-t, m-1)-ABMT (B'', A''): (w,u) edge iff w beats u in >= m-t inner lists
                assert abmt_edge(m - t, inner, w, u) == (not abmt_edge(t, lists, u, w))
        for C in subsets_upto(App, comb(m - 1, t)):  # Lemma M_A
            assert not dominates(t, lists, C, Bpp, True)
        side, S = solve(m - t, inner, Bpp, App)  # first side of H is B''
        assert side == 'A' and S <= Bpp and len(S) <= comb(m - 1, t - 1)
        assert all(any(not abmt_edge(t, lists, u, w) for w in S) for u in App)
        A2 = frozenset(x for x in A if idx[x] < dB)
        assert A <= A2 | App and dominates(t, lists, DB, A2, False)
        out = DB | S
        assert dominates(t, lists, out, A, False) and len(out) <= comb(m, t - 1)
        results.append(('B', out))
    return results[0]


def tournament_edge(lists, k, u, v):
    return sum(1 for L in lists if L[u] < L[v]) >= k


def is_dominating(n, lists, k, W):
    for v in range(n):
        if v in W:
            continue
        if not any(tournament_edge(lists, k, u, v) for u in W):
            return False
    return True


def check_T(k, n, perm_lists):
    """perm_lists: list of 2k-1 tuples (vertex order, top first). Returns (n_allowed_sets, alg_side, alg_size)."""
    lists = [{v: i for i, v in enumerate(p)} for p in perm_lists]
    bound = comb(2 * k - 1, k)
    # 2-product: vertex v -> ('o',v); copy v* -> ('c',v) directly below v
    plists = []
    for p in perm_lists:
        seq = []
        for v in p:
            seq += [('o', v), ('c', v)]
        plists.append({x: i for i, x in enumerate(seq)})
    Vo = [('o', v) for v in range(n)]
    Vc = [('c', v) for v in range(n)]
    # Fidler's combinatorial 2-product T* vs the tournament realized by the product lists
    def Tstar(x, y):  # True iff (x,y) in E(T*), x != y
        (sx, u), (sy, v) = x, y
        if u == v:
            return sx == 'o'  # (w, w*)
        return tournament_edge(lists, k, u, v)
    allv = Vo + Vc
    for x in allv:
        for y in allv:
            if x != y:
                assert tournament_edge(plists, k, x, y) == Tstar(x, y), (x, y)
    # (k,2k-1)-ABMT (V, V*) on the product lists: same V-V* edges
    for x in Vo:
        for y in Vc:
            assert abmt_edge(k, plists, x, y) == Tstar(x, y)
            assert (not abmt_edge(k, plists, x, y)) == Tstar(y, x)
    side, S = solve(k, plists, Vo, Vc)
    allowed = []
    for C in subsets_upto(Vo, comb(2 * k - 1, k)):
        if dominates(k, plists, C, Vc, True):
            allowed.append(('A', C))
    for D in subsets_upto(Vc, comb(2 * k - 1, k - 1)):
        if dominates(k, plists, D, Vo, False):
            allowed.append(('B', D))
    assert allowed, "theorem alternative exists"
    # liveness / exactness: over ALL subsets (any size), C -> V* in the ABMT iff C dominates T, and
    # W* -> V iff every vertex of V has an in-neighbour in W; count the subsets on which the check says "no"
    global LIVE_NO
    for C in subsets_upto(Vo, n):
        W = frozenset(v for (_, v) in C)
        assert dominates(k, plists, C, Vc, True) == is_dominating(n, lists, k, W)
        if not is_dominating(n, lists, k, W):
            LIVE_NO += 1
    for D in subsets_upto(Vc, n):
        W = frozenset(v for (_, v) in D)
        assert dominates(k, plists, D, Vo, False) == all(any(tournament_edge(lists, k, u, v) for u in W) for v in range(n))
    assert (side, S) in allowed
    for sd, X in allowed:
        W = frozenset(v for (_, v) in X)
        assert len(W) <= bound
        assert is_dominating(n, lists, k, W), (perm_lists, sd, X)
        if sd == 'B':  # the projection then dominates every vertex of V, including its own members
            for v in range(n):
                assert any(tournament_edge(lists, k, u, v) for u in W)
    return (sum(1 for sd, _ in allowed if sd == 'A'), sum(1 for sd, _ in allowed if sd == 'B')), side, len(S)


LIVE_NO = 0


def main():
    k, nmin, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    samples = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    rng = random.Random(seed)
    print(f"coro_check k={k} lists={2*k-1} n={nmin}..{nmax} mode={'exhaustive (P_1=id, multisets)' if samples == 0 else f'random sample {samples}, seed {seed}'} bound C(2k-1,k)={comb(2*k-1,k)}")
    for n in range(nmin, nmax + 1):
        t0 = time.process_time()
        perms = list(itertools.permutations(range(n)))
        ident = tuple(range(n))
        cnt = 0; tot_allowed = 0; totA = 0; totB = 0; sides = {'A': 0, 'B': 0}; maxalg = 0
        if samples == 0:
            it = itertools.combinations_with_replacement(perms, 2 * k - 2)
        else:
            it = (tuple(rng.choice(perms) for _ in range(2 * k - 2)) for _ in range(samples))
        for rest in it:
            na, sd, sz = check_T(k, n, [ident] + list(rest))
            cnt += 1; tot_allowed += na[0] + na[1]; totA += na[0]; totB += na[1]; sides[sd] += 1; maxalg = max(maxalg, sz)
        print(f"n={n} tournaments={cnt} allowed-sets projected and checked={tot_allowed} (A-side {totA}, B-side {totB}) alg-side A={sides['A']} B={sides['B']} max alg |set|={maxalg} fails=0 cpu={time.process_time()-t0:.1f}s", flush=True)
    print(f"liveness: subsets of V whose projection-domination check correctly answered NO (non-dominating sets) = {LIVE_NO}; equivalences C->V* <=> C dominates T and W*->V <=> W dominates all of V held on every subset")
    print("DONE all assertions passed")


if __name__ == '__main__':
    main()
