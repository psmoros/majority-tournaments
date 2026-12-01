"""certcheck.py -- standalone checker of the t = 3 and t = 4 tail certificates of object/PROOF.md (Sections 1-3).

Written for this package from the definitions in PROOF.md, not from the claim's programs. Python standard library
only; every test is exact (integers and fractions.Fraction; no floating point, no LP solver).

usage: python3 -I certcheck.py T CERTFILE [C]        (C defaults to 99/100)

Line format (PROOF.md Section 2):  i_0 .. i_6 | size | den | u_0 .. u_{t-1} | r:w;r:w;...
  i_i   index of coordinate i's order in itertools.permutations(range(t)) (lexicographic), listing the points from
        lowest to highest; rank_i(j) = position of j in that permutation (rank 0 = lowest).
  r     a piece: 7 digits in {0..t}; point j is covered in coordinate i iff rank_i(j) < r_i.
  w     an integer weight >= 0; the weights sum to den > 0; lambda_k = w_k / den.
  u_j   exact rationals (n/d or integers, any sign).

Per line it checks (all must hold):
  F  format: exactly 5 '|' fields, exactly 7 indices in 0..t!-1, exactly t values u_j, pieces of exactly 7 digits;
  N  no source: there is no point a such that for every other point b, a is above b in at least 4 coordinates;
  A  every piece is admissible: every point is covered in at least 4 coordinates;
  W  weights are integers >= 0 summing to den, den > 0;
  T  all 7t tail inequalities G_i(h) <= U_i(h), i = 0..6, h = 1..t, where G_i(h) = sum{lambda_k : r^k_i >= h} and
     U_i(h) = sum{u_j : rank_i(j) >= h-1}  (hypotheses of Lemma 2.1);
  B  bound: sum_j u_j <= C;
  K  canonical form: the line's tuple equals the lexicographically least sorted tuple over all t! relabellings;
  S  stated size = orbit size = (number of distinct sorted relabelled images) * 7! / prod(mult!).
Over the file: tuples pairwise distinct, and the sizes sum to N_t = the number of labelled no-source 7-tuples, which
this program computes itself by a dynamic program (Lemma 3.2: completeness). Last line PASS or FAIL.
"""
import itertools
import math
import sys
from fractions import Fraction


def labelled_nosource(t):
    """number of labelled 7-tuples of orders of t points with no source (4-of-7 majority).
    A source is unique, so #(with source) = t * #(point 0 is a source); the latter is a DP over the 7 coordinates on
    the counters c_b = #(coordinates with 0 above b), b = 1..t-1, capped at 4."""
    perms = list(itertools.permutations(range(t)))
    steps = []
    for p in perms:
        rk = [0] * t
        for q, j in enumerate(p):
            rk[j] = q
        steps.append(tuple(1 if rk[0] > rk[b] else 0 for b in range(1, t)))
    st = {tuple([0] * (t - 1)): 1}
    for _ in range(7):
        nst = {}
        for s, c in st.items():
            for v in steps:
                k = tuple(min(4, a + b) for a, b in zip(s, v))
                nst[k] = nst.get(k, 0) + c
        st = nst
    src0 = sum(c for s, c in st.items() if all(a >= 4 for a in s))
    return len(perms) ** 7 - t * src0


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        print('FAIL')
        return 1
    t = int(sys.argv[1])
    fn = sys.argv[2]
    C = Fraction(sys.argv[3]) if len(sys.argv) > 3 else Fraction(99, 100)
    if t < 2 or t > 6:
        print('t out of range')
        print('FAIL')
        return 1
    perms = list(itertools.permutations(range(t)))
    nperm = len(perms)
    pindex = {p: a for a, p in enumerate(perms)}
    ranks = []                       # ranks[a][j] = rank of point j in order a
    for p in perms:
        rk = [0] * t
        for q, j in enumerate(p):
            rk[j] = q
        ranks.append(rk)
    # relabelling g maps index a to the index of (g(P[a][0]), ..., g(P[a][t-1]))
    relab = [[pindex[tuple(g[x] for x in perms[a])] for a in range(nperm)] for g in perms]
    f7 = math.factorial(7)
    NT = labelled_nosource(t)
    print(f't={t} file={fn.split("/")[-1]} bound C={C}; labelled no-source 7-tuples N_{t} = {NT:,} (DP of this program)')

    seen = set()
    nlines = 0
    size_sum = 0
    maxbound = None
    bad = {k: 0 for k in 'FNAWTBKS'}
    first_bad = []

    def flag(code, ln, msg):
        bad[code] += 1
        if len(first_bad) < 10:
            first_bad.append(f'line {ln}: [{code}] {msg}')

    with open(fn, 'r', encoding='ascii') as fh:
        for ln, line in enumerate(fh, 1):
            line = line.rstrip('\n')
            if not line.strip():
                flag('F', ln, 'empty line')
                continue
            nlines += 1
            # ---------------- F: format
            fields = [x.strip() for x in line.split('|')]
            try:
                if len(fields) != 5:
                    raise ValueError(f'{len(fields)} fields')
                I = tuple(int(x) for x in fields[0].split())
                if len(I) != 7 or any(a < 0 or a >= nperm for a in I):
                    raise ValueError('index tuple not 7 entries in range')
                size = int(fields[1])
                den = int(fields[2])
                u = [Fraction(x) for x in fields[3].split()]
                if len(u) != t:
                    raise ValueError(f'{len(u)} u values')
                pieces = []
                for item in fields[4].split(';'):
                    rs, ws = item.split(':')
                    if len(rs) != 7 or any(ch not in '0123456789' for ch in rs):
                        raise ValueError(f'bad piece {rs!r}')
                    r = tuple(int(ch) for ch in rs)
                    if any(x > t for x in r):
                        raise ValueError(f'piece digit > t in {rs}')
                    if not ws.strip().isdigit():
                        raise ValueError(f'bad weight {ws!r}')
                    pieces.append((r, int(ws)))
            except (ValueError, ZeroDivisionError) as e:
                flag('F', ln, str(e))
                continue
            rk = [ranks[a] for a in I]                       # rk[i][j]
            # ---------------- N: no source
            for a in range(t):
                if all(sum(1 for i in range(7) if rk[i][a] > rk[i][b]) >= 4 for b in range(t) if b != a):
                    flag('N', ln, f'point {a} is a source')
                    break
            # ---------------- A: admissible pieces
            for r, w in pieces:
                if any(sum(1 for i in range(7) if rk[i][j] < r[i]) < 4 for j in range(t)):
                    flag('A', ln, f'piece {"".join(map(str, r))} not admissible')
                    break
            # ---------------- W: weights
            if den <= 0 or sum(w for r, w in pieces) != den:
                flag('W', ln, f'weights sum {sum(w for r, w in pieces)} != den {den} (or den <= 0)')
            else:
                # ---------------- T: tail inequalities, exact
                ok = True
                for i in range(7):
                    for h in range(1, t + 1):
                        G = Fraction(sum(w for r, w in pieces if r[i] >= h), den)
                        U = sum((u[j] for j in range(t) if rk[i][j] >= h - 1), Fraction(0))
                        if G > U:
                            ok = False
                if not ok:
                    flag('T', ln, 'a tail inequality G_i(h) <= U_i(h) fails')
            # ---------------- B: bound
            bnd = sum(u, Fraction(0))
            if bnd > C:
                flag('B', ln, f'bound {bnd} > {C}')
            if maxbound is None or bnd > maxbound:
                maxbound = bnd
            # ---------------- K, S: canonical form and orbit size
            imgs = set(tuple(sorted(g[a] for a in I)) for g in relab)
            if I != min(imgs):
                flag('K', ln, 'tuple is not its canonical form')
            mult = 1
            for a in set(I):
                mult *= math.factorial(I.count(a))
            orbit = len(imgs) * f7 // mult
            if size != orbit:
                flag('S', ln, f'stated size {size} != orbit size {orbit}')
            if I in seen:
                flag('K', ln, 'duplicate tuple')
            seen.add(I)
            size_sum += size

    print(f'lines {nlines}; distinct tuples {len(seen)}; stated sizes sum {size_sum:,}; required N_{t} = {NT:,}')
    print(f'largest certificate bound {maxbound} (<= {C} required)')
    print('defects: ' + ' '.join(f'{k}={v}' for k, v in bad.items()))
    for s in first_bad:
        print('  ' + s)
    ok = (nlines > 0 and all(v == 0 for v in bad.values()) and len(seen) == nlines and size_sum == NT)
    print(f'complete list (distinct canonical no-source representatives, sizes sum to N_{t}): {ok}')
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
