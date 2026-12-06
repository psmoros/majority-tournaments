"""Helper for frrand7.py. simplex_dual(A,k,t): exact Fractions Bland-rule simplex for
FR(s) = min{1^T u : u >= 0, A u >= k} with the dual max{k 1^T y : A^T y <= 1, y >= 0}."""
from fractions import Fraction as Fr
def ranks(s, t):
    D = len(s); return [[s[i].index(j) + 1 for i in range(D)] for j in range(t)]
def Amat(rk, t, D):
    # A[j][j'] = #{i : r_{j',i} >= r_{j,i}}
    return [[sum(1 for i in range(D) if rk[jp][i] >= rk[j][i]) for jp in range(t)] for j in range(t)]
def simplex_dual(A, k, t):
    m = t
    T = [[Fr(A[j][jp]) for j in range(t)] + [Fr(1) if c == jp else Fr(0) for c in range(m)] + [Fr(1)] for jp in range(m)]
    obj = [Fr(-k)]*t + [Fr(0)]*m + [Fr(0)]
    basis = [t + jp for jp in range(m)]
    while True:
        ent = next((c for c in range(t+m) if obj[c] < 0), None)
        if ent is None: break
        rows = [(T[r][-1] / T[r][ent], basis[r], r) for r in range(m) if T[r][ent] > 0]
        _, _, r = min(rows)
        piv = T[r][ent]; T[r] = [a / piv for a in T[r]]
        for r2 in range(m):
            if r2 != r and T[r2][ent] != 0:
                f = T[r2][ent]; T[r2] = [a - f*b for a, b in zip(T[r2], T[r])]
        f = obj[ent]; obj = [a - f*b for a, b in zip(obj, T[r])]
        basis[r] = ent
    y = [Fr(0)]*t
    for r, b in enumerate(basis):
        if b < t: y[b] = T[r][-1]
    u = [obj[t + jp] for jp in range(m)]
    return y, k*sum(y), u
def fr_cert(s, k, t):
    """exact FR with certificate check; returns (FR, u, y, A, B)."""
    D = len(s); rk = ranks(s, t); A = Amat(rk, t, D)
    y, val, u = simplex_dual(A, k, t)
    okp = all(x >= 0 for x in u) and all(sum(A[j][jp]*u[jp] for jp in range(t)) >= k for j in range(t))
    okd = all(x >= 0 for x in y) and all(sum(A[j][jp]*y[j] for j in range(t)) <= 1 for jp in range(t))
    assert okp and okd and sum(u) == val, "certificate failure"
    B = [sum(r) for r in rk]
    return val, u, y, A, B
