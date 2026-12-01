# t2_counts.py (lens proof-audit): independent counts for the completeness argument (Section 3.2), stdlib only.
# Orders of {0..t-1} = permutations listed lowest -> highest. G = S_t (relabel points: order x -> g o x) x S_7
# (permute coordinates) acting on 7-tuples of orders. Prints, for t = 3, 4, 5:
#  (1) labelled no-source 7-tuples = (t!)^7 - t * #(point 0 is a source)  (a source is unique: 2-sets have one);
#  (2) all orbits (Burnside) and (3) NO-SOURCE orbits by Burnside: fixed tuples of (g, rho) are built cycle by cycle
#      (a rho-cycle of length l is (x, g x, ..., g^{l-1} x) and needs g^l = e); a source of a fixed tuple is fixed by g,
#      so #fixed-with-source = sum over fixed points a of g of #(fixed tuples with a a source), counted by a capped DP.
import itertools, math, sys, time
from collections import Counter
from fractions import Fraction
def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p): yield (p,) + rest
def class_size(lam, n):   # number of permutations of S_n with cycle type lam
    c = Counter(lam); d = 1
    for l, m in c.items(): d *= l ** m * math.factorial(m)
    return math.factorial(n) // d
def compose(g, x): return tuple(g[v] for v in x)        # relabel every entry of order x by g
def power(g, m):
    r = tuple(range(len(g)))
    for _ in range(m): r = compose(g, r)
    return r
def run(t):
    t0 = time.time()
    P = list(itertools.permutations(range(t))); e = tuple(range(t)); F = math.factorial(t)
    # (1) labelled DP
    inc = Counter()
    for x in P:
        pos = {v: q for q, v in enumerate(x)}
        inc[tuple(int(pos[0] > pos[b]) for b in range(1, t))] += 1
    st = Counter({(0,) * (t - 1): 1})
    for _ in range(7):
        new = Counter()
        for s, n in st.items():
            for d, m in inc.items(): new[tuple(min(4, a + b) for a, b in zip(s, d))] += n * m
        st = new
    src0 = sum(n for s, n in st.items() if min(s) >= 4)
    lab_nosrc = F ** 7 - t * src0
    # classes of S_t: representative per cycle type
    reps = {}
    for g in P:
        seen = set(); lam = []
        for v in range(t):
            if v in seen: continue
            l = 0; w = v
            while w not in seen: seen.add(w); w = g[w]; l += 1
            lam.append(l)
        reps.setdefault(tuple(sorted(lam, reverse=True)), [g, 0])[1] += 1
    tot_all = Fraction(0); tot_ns = Fraction(0)
    for lamg, (g, csz) in reps.items():
        ordg = math.lcm(*lamg)
        fixed_pts = [a for a in range(t) if g[a] == a]
        ginv = tuple(sorted(range(t), key=lambda v: g[v]))
        for lam in partitions(7):
            if any(l % ordg for l in lam): continue          # some cycle has g^l != e: no fixed tuples
            fix_all = F ** len(lam)
            fix_src = 0
            for a in fixed_pts:
                others = [b for b in range(t) if b != a]
                st = Counter({(0,) * (t - 1): 1})
                for l in lam:
                    incs = Counter()
                    gm = [power(ginv, m) for m in range(l)]
                    for x in P:
                        pos = {v: q for q, v in enumerate(x)}
                        # order g^m o x: label a sits at pos[a] (g fixes a), label b sits at pos[g^{-m}(b)]
                        incs[tuple(sum(int(pos[a] > pos[gm[m][b]]) for m in range(l)) for b in others)] += 1
                    new = Counter()
                    for s, n in st.items():
                        for d, m in incs.items(): new[tuple(min(4, p + q) for p, q in zip(s, d))] += n * m
                    st = new
                fix_src += sum(n for s, n in st.items() if min(s) >= 4)
            w = csz * class_size(lam, 7)
            tot_all += w * fix_all; tot_ns += w * (fix_all - fix_src)
    G = F * math.factorial(7)
    oa, on = tot_all / G, tot_ns / G
    print(f"t={t}: labelled no-source 7-tuples={lab_nosrc} (of (t!)^7={F**7}); orbits all={oa} no-source={on} "
          f"(integral: {oa.denominator == 1 and on.denominator == 1}) sec={time.time()-t0:.1f}", flush=True)
for t in map(int, sys.argv[1:] or ['3', '4', '5']): run(t)
