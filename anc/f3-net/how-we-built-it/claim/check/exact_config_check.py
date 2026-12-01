"""Pure-fractions check, straight from the definition (no type logic): V(p) = min sum x over x with
x_i in {0} U {p_{j,i}} such that every point j has x_i >= p_{j,i} in >= 3 coordinates (an optimal x can always be
lowered to such values). Prints V(p*) for the exact optimum of the first arg-max orbit, and the majority
tournament on the 4 points (a beats b iff a_i > b_i in >= 3 coordinates)."""
import json, itertools, sys
from fractions import Fraction as F
doc = json.load(open(sys.argv[1]))
ne = [o for o in doc['orbits'] if o['realisable']]
cstar = max(F(o['c']) for o in ne)
o = sorted([o for o in ne if F(o['c']) == cstar], key=lambda o: o['rep'])[0]
p = [[F(x) for x in row] for row in o['primal']]
t = len(p)
best = None
for x in itertools.product(*[[F(0)] + [p[j][i] for j in range(t)] for i in range(5)]):
    if all(sum(1 for i in range(5) if x[i] >= p[j][i]) >= 3 for j in range(t)):
        s = sum(x)
        if best is None or s < best:
            best = s
print('orbit', ' '.join(o['rep']), 'c =', o['c'])
for j in range(t):
    print(f'  point {j}:', ' '.join(str(v) for v in p[j]), ' sum', sum(p[j]))
print('V(p*) from the definition =', best, '; equals c:', best == cstar)
for a in range(t):
    print(f'  point {a} beats', [b for b in range(t) if b != a and sum(1 for i in range(5) if p[a][i] > p[b][i]) >= 3])
