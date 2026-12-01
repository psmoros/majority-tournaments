#!/usr/bin/env python
"""LP stage (lens enum-py). For each orbit representative (5 order strings, highest first):
  - source flag, realisability: exact rational witness point (strict) or exact emptiness certificate nu
    (sum nu = 0, every partial prefix sum of nu along every coordinate order >= 0, one > 0);
  - float LP value via HiGHS (dual form, minimal pieces only);
  - exact dual certificate (lambda over pieces, nu, mu = prefix sums) and, when found, an exact primal
    optimal point p* in the closure (so the LP value is exact: c = min_k L_k(p*)).
Usage: lp_certs.py t orbitfile outjsonl worker nworkers
"""
import sys, json, itertools, time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

t = int(sys.argv[1]); orbfile = sys.argv[2]; outp = sys.argv[3]
wk = int(sys.argv[4]); nw = int(sys.argv[5])
D = 5

def pieces_min(S):
    pos = [{int(ch): q for q, ch in enumerate(s)} for s in S]
    def feas(r):
        for j in range(t):
            if sum(1 for i in range(D) if pos[i][j] >= r[i]) < 3:
                return False
        return True
    out = []
    for r in itertools.product(range(t + 1), repeat=D):
        if not feas(r):
            continue
        ok = True
        for i in range(D):
            if r[i] < t:
                r2 = list(r); r2[i] += 1
                if feas(r2):
                    ok = False; break
        if ok:
            out.append(r)
    return out, pos

def has_source(pos):
    for j in range(t):
        if all(sum(1 for i in range(D) if pos[i][j] < pos[i][k]) >= 3 for k in range(t) if k != j):
            return True
    return False

def var(j, i):
    return j * D + i

def solve_exact(rows, rhs, n):
    """rows: list of dict col->Fraction; returns unique solution list or None (also None if inconsistent)."""
    M = [[F(r.get(c, 0)) for c in range(n)] + [F(b)] for r, b in zip(rows, rhs)]
    piv_cols = []; rk = 0
    for c in range(n):
        p = None
        for i in range(rk, len(M)):
            if M[i][c] != 0:
                p = i; break
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        pv = M[rk][c]
        M[rk] = [v / pv for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        piv_cols.append(c); rk += 1
        if rk == len(M):
            break
    for i in range(rk, len(M)):
        if M[i][n] != 0:
            return None
    if rk < n:
        return None
    x = [F(0)] * n
    for i, c in enumerate(piv_cols):
        x[c] = M[i][n]
    return x

def mu_from(S, pos, lam_pieces, nu):
    """mu[i][r] for r=1..t : prefix sums along coordinate i of nu_j - Lambda_{j,i}."""
    mu = []
    for i in range(D):
        acc = F(0); row = []
        for q in range(t):
            j = int(S[i][q])
            Lam = sum((l for r, l in lam_pieces if r[i] == q), F(0))
            acc += nu[j] - Lam
            row.append(acc)
        mu.append(row)
    return mu

def piece_val(S, r, p):
    return sum((p[int(S[i][r[i]])][i] for i in range(D) if r[i] < t), F(0))

def process(S, size):
    rec = {"rep": S, "size": size}
    P, pos = pieces_min(S)
    rec["n_min_pieces"] = len(P)
    rec["source"] = has_source(pos)
    if t == 3:
        rec["cyclic"] = not rec["source"]
    # ---------- realisability ----------
    # emptiness LP over nu: max sum of partial prefixes, prefixes>=0, sum nu=0, -1<=nu<=1
    A = []; obj = np.zeros(t)
    for i in range(D):
        for r in range(1, t):
            row = np.zeros(t)
            for q in range(r):
                row[int(S[i][q])] += 1
            A.append(-row); obj -= row
    res = linprog(obj, A_ub=np.array(A), b_ub=np.zeros(len(A)), A_eq=np.ones((1, t)), b_eq=[0],
                  bounds=[(-1, 1)] * t, method="highs-ds")
    empty_val = -res.fun
    rec["realisable"] = None
    if empty_val > 1e-7:
        for den in (1, 2, 3, 4, 6, 12, 60, 1000, 10 ** 6):
            nu = [F(v).limit_denominator(den) for v in res.x]
            s = sum(nu)
            if s != 0:
                continue
            prefs = []
            for i in range(D):
                acc = F(0)
                for q in range(t - 1):
                    acc += nu[int(S[i][q])]; prefs.append(acc)
            if all(x >= 0 for x in prefs) and any(x > 0 for x in prefs):
                rec["realisable"] = False
                rec["empty_cert"] = [str(x) for x in nu]
                break
    if rec["realisable"] is None:
        # witness: max s s.t. gaps >= s, p>=0, sums = 1 ; vars p (t*D), s
        nv = t * D + 1
        Aub = [];
        for i in range(D):
            for q in range(t - 1):
                row = np.zeros(nv); row[var(int(S[i][q]), i)] = -1; row[var(int(S[i][q + 1]), i)] = 1; row[-1] = 1
                Aub.append(row)
        Aeq = np.zeros((t, nv))
        for j in range(t):
            for i in range(D):
                Aeq[j, var(j, i)] = 1
        c = np.zeros(nv); c[-1] = -1
        res = linprog(c, A_ub=np.array(Aub), b_ub=np.zeros(len(Aub)), A_eq=Aeq, b_eq=np.ones(t),
                      bounds=[(0, None)] * (t * D) + [(None, 1)], method="highs")
        smax = -res.fun
        rec["witness_margin_float"] = smax
        if smax > 1e-9:
            for den in (10 ** 4, 10 ** 6, 10 ** 9):
                p = [[max(F(0), F(res.x[var(j, i)]).limit_denominator(den)) for i in range(D)] for j in range(t)]
                for j in range(t):
                    i0 = max(range(D), key=lambda i: p[j][i])
                    p[j][i0] = 1 - sum(p[j][i] for i in range(D) if i != i0)
                ok = all(x >= 0 for row in p for x in row) and all(sum(row) == 1 for row in p)
                ok = ok and all(p[int(S[i][q])][i] > p[int(S[i][q + 1])][i] for i in range(D) for q in range(t - 1))
                if ok:
                    rec["realisable"] = True
                    rec["witness"] = [[str(x) for x in row] for row in p]
                    break
    # ---------- LP value: dual form ----------
    K = len(P); nv = K + t
    Aub = []
    for i in range(D):
        for r in range(1, t + 1):
            row = np.zeros(nv)
            for k, pc in enumerate(P):
                if pc[i] < r:
                    row[k] += 1
            for q in range(r):
                row[K + int(S[i][q])] -= 1
            Aub.append(row)
    Aeq = np.zeros((1, nv)); Aeq[0, :K] = 1
    cobj = np.zeros(nv); cobj[K:] = 1
    res = linprog(cobj, A_ub=np.array(Aub), b_ub=np.zeros(len(Aub)), A_eq=Aeq, b_eq=[1],
                  bounds=[(0, None)] * K + [(None, None)] * t, method="highs-ds")
    assert res.status == 0, res.message
    lpf = res.fun
    rec["lp_float"] = lpf
    lam = res.x[:K]; nuf = res.x[K:]
    slack = -(np.array(Aub) @ res.x)    # = mu values (>=0)
    cert = None
    # exact path from support / tight rows
    for tol in (1e-9, 1e-7, 1e-11, 1e-5):
        Ssup = [k for k in range(K) if lam[k] > tol]
        tight = [ri for ri in range(len(Aub)) if slack[ri] < tol]
        n = len(Ssup) + t
        rows = []; rhs = []
        for ri in tight:
            i, r = divmod(ri, t); r += 1
            d = {}
            for a, k in enumerate(Ssup):
                if P[k][i] < r:
                    d[a] = d.get(a, 0) + 1
            for q in range(r):
                cidx = len(Ssup) + int(S[i][q]); d[cidx] = d.get(cidx, 0) - 1
            rows.append(d); rhs.append(0)
        rows.append({a: 1 for a in range(len(Ssup))}); rhs.append(1)
        x = solve_exact(rows, rhs, n)
        if x is None:
            continue
        lp_ = [(P[k], x[a]) for a, k in enumerate(Ssup)]
        nu = x[len(Ssup):]
        if any(l < 0 for _, l in lp_):
            continue
        mu = mu_from(S, pos, lp_, nu)
        if all(v >= 0 for row in mu for v in row):
            cert = (lp_, nu, mu); break
    if cert is None:
        # fallback: rationalise floats, renormalise lambda, raise nu uniformly until mu >= 0
        for den in (10 ** 3, 10 ** 5, 10 ** 7):
            lp_ = [(P[k], F(lam[k]).limit_denominator(den)) for k in range(K) if lam[k] > 1e-12]
            lp_ = [(r, l) for r, l in lp_ if l > 0]
            sl = sum(l for _, l in lp_)
            lp_ = [(r, l / sl) for r, l in lp_]
            nu = [F(v).limit_denominator(den) for v in nuf]
            mu = mu_from(S, pos, lp_, nu)
            mn = min(v / (r + 1) for row in mu for r, v in enumerate(row))
            if mn < 0:
                # adding e to every nu_j adds e*(r+1) to mu[i][r]
                nu = [v - mn for v in nu]
                mu = mu_from(S, pos, lp_, nu)
            if all(v >= 0 for row in mu for v in row):
                cert = (lp_, nu, mu); rec["cert_route"] = "rounded"; break
    assert cert is not None, S
    lp_, nu, mu = cert
    cval = sum(nu)
    rec.setdefault("cert_route", "exact_basis")
    rec["c"] = str(cval)
    rec["lambda"] = [[list(r), str(l)] for r, l in lp_]
    rec["nu"] = [str(v) for v in nu]
    rec["mu"] = [[str(v) for v in row] for row in mu]
    assert float(cval) >= lpf - 1e-7, (S, cval, lpf)
    # ---------- exact primal point (lower bound) ----------
    nvp = t * D + 1
    Aub = []
    for pc in P:
        row = np.zeros(nvp); row[-1] = 1
        for i in range(D):
            if pc[i] < t:
                row[var(int(S[i][pc[i]]), i)] -= 1
        Aub.append(row)
    chain = []
    for i in range(D):
        for q in range(t):
            row = np.zeros(nvp)
            row[var(int(S[i][q]), i)] = -1
            if q + 1 < t:
                row[var(int(S[i][q + 1]), i)] = 1
            chain.append(row)
    Aub_all = np.array(Aub + chain)
    Aeq = np.zeros((t, nvp))
    for j in range(t):
        for i in range(D):
            Aeq[j, var(j, i)] = 1
    cp = np.zeros(nvp); cp[-1] = -1
    res = linprog(cp, A_ub=Aub_all, b_ub=np.zeros(len(Aub_all)), A_eq=Aeq, b_eq=np.ones(t),
                  bounds=[(None, None)] * nvp, method="highs-ds")
    rec["primal"] = None; rec["exact_value"] = False
    if res.status == 0:
        sl = -(Aub_all @ res.x)
        for tol in (1e-9, 1e-7, 1e-11):
            rows = []; rhs = []
            for ri in range(len(Aub_all)):
                if sl[ri] < tol:
                    rows.append({cidx: int(v) for cidx, v in enumerate(Aub_all[ri]) if v != 0}); rhs.append(0)
            for j in range(t):
                rows.append({var(j, i): 1 for i in range(D)}); rhs.append(1)
            x = solve_exact(rows, rhs, nvp)
            if x is None:
                continue
            p = [[x[var(j, i)] for i in range(D)] for j in range(t)]
            okc = all(p[int(S[i][q])][i] >= p[int(S[i][q + 1])][i] for i in range(D) for q in range(t - 1)) \
                and all(p[int(S[i][t - 1])][i] >= 0 for i in range(D))
            if not okc:
                continue
            vmin = min(piece_val(S, pc, p) for pc in P)
            if vmin == cval:
                rec["primal"] = [[str(v) for v in row] for row in p]
                rec["exact_value"] = True
                break
    return rec

orbs = []
with open(orbfile) as f:
    for ln in f:
        a = ln.split()
        if a:
            orbs.append((a[:5], int(a[5])))
done = set()
try:
    with open(outp) as f:
        for ln in f:
            done.add(' '.join(json.loads(ln)["rep"]))
except FileNotFoundError:
    pass
t0 = time.time(); cnt = 0
with open(outp, 'a') as fo:
    for idx_, (S, size) in enumerate(orbs):
        if idx_ % nw != wk or ' '.join(S) in done:
            continue
        rec = process(S, size)
        fo.write(json.dumps(rec) + '\n'); fo.flush()
        cnt += 1
        if cnt % 100 == 0:
            print(f'worker {wk}: {cnt} done, {time.time()-t0:.0f}s', flush=True)
print(f'worker {wk}: finished {cnt} new orbits in {time.time()-t0:.1f}s', flush=True)
