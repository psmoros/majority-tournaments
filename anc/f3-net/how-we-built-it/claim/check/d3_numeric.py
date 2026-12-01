# D3 (t=3) statistic that PREREG's "Statistic" line asks to be reported with c*: max over closures of V for
# 3 points. HiGHS LP per orbit = NUMERICAL; exact LOWER bound by evaluating V exactly (definition, threshold form)
# at a rationalised arg-max point. Not a certificate.
import itertools, numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
t = 3
PERMS = list(itertools.permutations(range(t)))
def canon(strs):
    return min(tuple(sorted(''.join(str(g[int(ch)]) for ch in s) for s in strs)) for g in PERMS)
S_ALL = [''.join(map(str, p)) for p in PERMS]
orbits = {}
for tup in itertools.product(S_ALL, repeat=5):
    k = canon(tup); orbits[k] = orbits.get(k, 0) + 1
print("t=3 orbits", len(orbits), "size sum", sum(orbits.values()), "(6^5 =", 6**5, ")")
def V_exact(P):
    best = None
    for xs in itertools.product(*[sorted({F(0)} | {P[j][i] for j in range(t)}) for i in range(5)]):
        if all(sum(1 for i in range(5) if xs[i] >= P[j][i]) >= 3 for j in range(t)):
            s = sum(xs); best = s if best is None or s < best else best
    return best
res = []
for S, size in orbits.items():
    pos = [{int(ch): q for q, ch in enumerate(s)} for s in S]
    pieces = [r for r in itertools.product(range(t + 1), repeat=5)
              if all(sum(1 for i in range(5) if r[i] < t and pos[i][j] >= r[i]) >= 3 for j in range(t))]
    nv = 1 + 5 * t   # z, p[j][i] at 1+5j+i
    A = []; b = []
    for r in pieces:          # z - L_r(p) <= 0
        row = np.zeros(nv); row[0] = 1
        for i in range(5):
            if r[i] < t: row[1 + 5 * int(S[i][r[i]]) + i] -= 1
        A.append(row); b.append(0)
    for i in range(5):        # -g <= 0
        for q in range(t):
            row = np.zeros(nv); row[1 + 5 * int(S[i][q]) + i] = -1
            if q < t - 1: row[1 + 5 * int(S[i][q + 1]) + i] = 1
            A.append(row); b.append(0)
    Aeq = np.zeros((t, nv)); 
    for j in range(t): Aeq[j, 1 + 5 * j:1 + 5 * j + 5] = 1
    cobj = np.zeros(nv); cobj[0] = -1
    sol = linprog(cobj, A_ub=np.array(A), b_ub=b, A_eq=Aeq, b_eq=np.ones(t), bounds=[(None, None)] + [(0, None)] * (5 * t), method="highs")
    res.append((-sol.fun, S, size, sol.x[1:].reshape(t, 5)))
res.sort(key=lambda x: -x[0])
print("NUMERICAL max over closures of V, t=3: %.10f at orbit %s (size %d); next values %s" % (res[0][0], ' '.join(res[0][1]), res[0][2], [round(x[0], 8) for x in res[1:4]]))
na = sum(1 for x in res if abs(x[0] - res[0][0]) < 1e-9); print("orbits within 1e-9 of max:", na)
X = res[0][3]
P = []
for row in X:
    q = [F(float(v)).limit_denominator(10000) for v in row]; s = sum(q); P.append([v / s for v in q])
v = V_exact(P)
print("exact V at rationalised arg-max point =", v, "~", float(v), "; point:", [[str(a) for a in row] for row in P])
print("ties in rationalised point:", [len({P[j][i] for j in range(t)}) < t for i in range(5)])
