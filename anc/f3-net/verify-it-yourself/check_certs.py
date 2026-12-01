"""check_certs.py -- standalone exact checker of the 4,095 certificates (Python 3 standard library only).

Written from the definitions (PREREG of the run; PROOF.md Sections 1-2 of the claim):
  Delta = {p in R^5 : p >= 0, sum p_i = 1}; for four points p_0..p_3 of Delta,
  V(p) = min { sum_i x_i : x >= 0, for every point j at least 3 coordinates i have x_i >= p_{j,i} }.
  A type S = (S_0..S_4): S_i lists the labels 0..3 from the highest to the lowest value of coordinate i.
  Closure constraints g_{i,q}(p) = p[S_i[q]][i] - p[S_i[q+1]][i] (q = 0,1,2), g_{i,3}(p) = p[S_i[3]][i].
  A piece r = (r_0..r_4), r_i in {0..4}: point j is covered in coordinate i iff r_i < 4 and pos_i(j) >= r_i;
  r is admissible iff every point is covered in at least 3 coordinates; L_r(p) = sum_{i: r_i<4} p[S_i[r_i]][i].
  A bound certificate (c, lambda, mu, nu) is valid iff the pieces are admissible, lambda >= 0, sum lambda = 1,
  mu >= 0, and identically in p:
      c - sum_k lambda_k L_{r^k}(p) = sum_{i,q} mu_{i,q} g_{i,q}(p) + sum_j nu_j (1 - sum_i p_{j,i}),
  i.e. 21 coefficient equalities (constant term and the 20 coefficients of p_{j,i}). It proves V <= c on the
  closed type (V <= L_r there for admissible r, and the right side is >= 0 there).
Every decision uses fractions.Fraction or int; no floating point, no LP solver. The float column of the orbit
list is never read.

Supplementary (reported, also required for PASS because the package states these counts): a strict witness
point (non-empty type) or an emptiness certificate (nu' with sum 0, all prefix sums over q = 0,1,2 >= 0 and one
> 0), and a closure point p* (field "primal") with V(p*) = c computed from the definition, so c is the exact
maximum of V on the closed type.

Usage: python3 -I check_certs.py ORBIT_LIST CERTS_GZ CERTS_SHA256 EXTREMAL_CONFIG
Exit status 0 iff every check holds; the last line is then "CERTIFICATES: all valid".
"""
import gzip
import hashlib
import itertools
import json
import re
import sys
from fractions import Fraction
from math import lcm

T = 4
LABELS = "0123"
RAT = re.compile(r"-?[0-9]+(/[0-9]+)?")
PERMS = ["".join(p) for p in itertools.permutations(LABELS)]
problems = []


def bad(msg):
    problems.append(msg)
    if len(problems) <= 20:
        print("PROBLEM: " + msg)


def frac(s):
    if not isinstance(s, str) or not RAT.fullmatch(s):
        raise ValueError("not an exact rational string: %r" % (s,))
    v = Fraction(s)
    return v


def is_type(rep):
    return isinstance(rep, list) and len(rep) == 5 and all(isinstance(x, str) and x in PERMS for x in rep)


def canonical(rep):
    best = None
    for g in PERMS:
        cand = sorted("".join(g[int(ch)] for ch in s) for s in rep)
        if best is None or cand < best:
            best = cand
    return best


def has_source(rep):
    pos = [[s.index(str(j)) for j in range(T)] for s in rep]
    for j in range(T):
        if all(sum(1 for i in range(5) if pos[i][j] < pos[i][k]) >= 3 for k in range(T) if k != j):
            return True
    return False


def V_threshold(p):
    """V(p) from the definition, threshold form: each x_i in {0} U {p_{j,i}} (exact, integer-scaled)."""
    D = 1
    for row in p:
        for v in row:
            D = lcm(D, v.denominator)
    P = [[int(v * D) for v in row] for row in p]
    opts = []
    for i in range(5):
        o = {}
        for x in [0] + [P[j][i] for j in range(T)]:
            packed = sum(1 << (3 * j) for j in range(T) if x >= P[j][i])
            if packed not in o or x < o[packed]:
                o[packed] = x
        opts.append(list(o.items()))

    def combine(lists):
        best = {}
        for combo in itertools.product(*lists):
            pk = sum(c[0] for c in combo)
            cost = sum(c[1] for c in combo)
            if pk not in best or cost < best[pk]:
                best[pk] = cost
        return best
    A = combine(opts[:2])
    B = combine(opts[2:])
    best = None
    for pa, ca in A.items():
        for pb, cb in B.items():
            tot = pa + pb
            if all(((tot >> (3 * j)) & 7) >= 3 for j in range(T)):
                if best is None or ca + cb < best:
                    best = ca + cb
    return Fraction(best, D)


def V_threesets(p):
    """V(p) from the definition, 3-set form: min over choices of a 3-set of coordinates per point."""
    triples = list(itertools.combinations(range(5), 3))
    best = None
    for choice in itertools.product(triples, repeat=T):
        x = [Fraction(0)] * 5
        for j, tr in enumerate(choice):
            for i in tr:
                if p[j][i] > x[i]:
                    x[i] = p[j][i]
        s = sum(x)
        if best is None or s < best:
            best = s
    return best


def in_closure(rep, p):
    if any(sum(row) != 1 for row in p):
        return False
    for i, s in enumerate(rep):
        col = [p[int(s[q])][i] for q in range(T)]
        if any(col[q] < col[q + 1] for q in range(T - 1)) or col[T - 1] < 0:
            return False
    return True


def strict(rep, p):
    if any(sum(row) != 1 for row in p) or any(v < 0 for row in p for v in row):
        return False
    for i, s in enumerate(rep):
        col = [p[int(s[q])][i] for q in range(T)]
        if any(col[q] <= col[q + 1] for q in range(T - 1)):
            return False
    return True


def matrix(m, rows, cols):
    if not (isinstance(m, list) and len(m) == rows and all(isinstance(r, list) and len(r) == cols for r in m)):
        raise ValueError("matrix shape")
    return [[frac(v) for v in r] for r in m]


def check_orbit(o):
    """Returns (c, nonempty, exact) or raises ValueError."""
    rep = o["rep"]
    if not is_type(rep) or rep != sorted(rep):
        raise ValueError("rep is not 5 sorted permutation strings of 0123")
    pos = [[s.index(str(j)) for j in range(T)] for s in rep]
    c = frac(o["c"])
    lam = o["lambda"]
    if not isinstance(lam, list) or not lam:
        raise ValueError("no pieces")
    total = Fraction(0)
    lhs = [[Fraction(0)] * 5 for _ in range(T)]       # coefficient of p_{j,i} in c - sum lambda_k L_k(p)
    for item in lam:
        r, w = item
        if not (isinstance(r, list) and len(r) == 5 and all(type(x) is int and 0 <= x <= T for x in r)):
            raise ValueError("bad piece %r" % (r,))
        for j in range(T):
            if sum(1 for i in range(5) if r[i] < T and pos[i][j] >= r[i]) < 3:
                raise ValueError("piece %r not admissible (point %d covered < 3 times)" % (r, j))
        w = frac(w)
        if w < 0:
            raise ValueError("negative lambda")
        total += w
        for i in range(5):
            if r[i] < T:
                lhs[int(rep[i][r[i]])][i] -= w
    if total != 1:
        raise ValueError("lambda sums to %s, not 1" % total)
    mu = matrix(o["mu"], 5, T)
    if any(v < 0 for row in mu for v in row):
        raise ValueError("negative mu")
    nu = o["nu"]
    if not (isinstance(nu, list) and len(nu) == T):
        raise ValueError("nu shape")
    nu = [frac(v) for v in nu]
    if c != sum(nu):
        raise ValueError("constant term: c = %s but sum nu = %s" % (c, sum(nu)))
    rhs = [[-nu[j]] * 5 for j in range(T)]
    for i in range(5):
        s = rep[i]
        for q in range(T):
            rhs[int(s[q])][i] += mu[i][q]
            if q < T - 1:
                rhs[int(s[q + 1])][i] -= mu[i][q]
    for j in range(T):
        for i in range(5):
            if lhs[j][i] != rhs[j][i]:
                raise ValueError("coefficient of p[%d][%d]: %s != %s" % (j, i, lhs[j][i], rhs[j][i]))
    # supplementary: emptiness / witness
    has_w, has_e = "witness" in o, "empty_cert" in o
    if has_w == has_e:
        raise ValueError("needs exactly one of witness and empty_cert")
    if has_w:
        if not strict(rep, matrix(o["witness"], T, 5)):
            raise ValueError("witness is not a strict point of the type")
        nonempty = True
    else:
        e = o["empty_cert"]
        if not (isinstance(e, list) and len(e) == T):
            raise ValueError("empty_cert shape")
        e = [frac(v) for v in e]
        if sum(e) != 0:
            raise ValueError("empty_cert does not sum to 0")
        prefix = [sum(e[int(s[k])] for k in range(q + 1)) for s in rep for q in range(T - 1)]
        if any(v < 0 for v in prefix) or not any(v > 0 for v in prefix):
            raise ValueError("empty_cert prefix sums fail")
        nonempty = False
    pstar = matrix(o["primal"], T, 5)
    if not in_closure(rep, pstar):
        raise ValueError("primal point not in the closed type")
    exact = V_threshold(pstar) == c
    if not exact:
        raise ValueError("V(primal) = %s differs from c = %s" % (V_threshold(pstar), c))
    return c, nonempty, exact


def main(argv):
    if len(argv) != 5:
        print("usage: check_certs.py ORBIT_LIST CERTS_GZ CERTS_SHA256 EXTREMAL_CONFIG")
        print("CERTIFICATES: not checked")
        return 2
    orbit_path, gz_path, want_sha, cfg_path = argv[1:]
    # 1. orbit list
    listed = {}
    order = []
    with open(orbit_path, encoding="ascii") as f:
        for n, line in enumerate(f, 1):
            if line.startswith("#") or not line.strip():
                continue
            w = line.split()
            # fields: 5 order strings, size, realisable, source, float LP value (never read), exact bound, exact flag
            if len(w) != 11:
                bad("orbit list line %d: %d fields, expected 11" % (n, len(w)))
                continue
            rep = w[:5]
            try:
                size = int(w[5])
                flags = (w[6], w[7], w[10])
                if any(x not in ("0", "1") for x in flags):
                    raise ValueError
                bound = frac(w[9])
            except ValueError:
                bad("orbit list line %d: bad size, flag or bound field" % n)
                continue
            key = " ".join(rep)
            if key in listed:
                bad("orbit list line %d repeats %s" % (n, key))
            listed[key] = (size, w[6] == "1", w[7] == "1", bound, w[10] == "1")
            order.append(key)
    print("orbit list: %d orbits, listed sizes sum %d" % (len(listed), sum(v[0] for v in listed.values())))
    # 2. certificates: decompress, hash, parse
    raw = gzip.decompress(open(gz_path, "rb").read())
    got = hashlib.sha256(raw).hexdigest()
    print("decompressed certificate file: %d bytes, sha256 %s" % (len(raw), got))
    if got != want_sha:
        bad("sha256 of the decompressed certificate file is not the expected %s" % want_sha)
    data = json.loads(raw.decode("ascii"))
    if data.get("t") != T:
        bad("certificate file is not for t = 4")
    orbits = data.get("orbits", [])
    print("certificate file: %d orbit certificates" % len(orbits))
    seen = set()
    n_valid = n_nonempty = n_exact = 0
    stats = {"all": [], "nonempty": [], "ne_nosource": [], "ne_source": []}
    tuples_ne = 0
    for k, o in enumerate(orbits):
        key = " ".join(o.get("rep", [])) if isinstance(o.get("rep"), list) else "?"
        if key in seen:
            bad("certificate %d repeats orbit %s" % (k, key))
            continue
        seen.add(key)
        if key not in listed:
            bad("certificate %d: orbit %s is not in the orbit list" % (k, key))
            continue
        size, realisable, source, bound, exact_flag = listed[key]
        try:
            c, nonempty, exact = check_orbit(o)
        except (ValueError, KeyError, TypeError, ZeroDivisionError) as e:
            bad("orbit %s: %s" % (key, e))
            continue
        if o.get("size") != size or o.get("source") is not source or o.get("realisable") is not realisable:
            bad("orbit %s: size/source/realisable differ between certificate file and orbit list" % key)
            continue
        if has_source(o["rep"]) != source:
            bad("orbit %s: source flag differs from the definition" % key)
            continue
        if nonempty != realisable or c != bound or exact != exact_flag:
            bad("orbit %s: certified bound, emptiness or exactness differs from the orbit list" % key)
            continue
        if not c < 1:
            bad("orbit %s: certified bound %s is not < 1" % (key, c))
        n_valid += 1
        n_exact += exact
        stats["all"].append((c, key, size))
        if nonempty:
            n_nonempty += 1
            tuples_ne += size
            stats["nonempty"].append((c, key, size))
            stats["ne_source" if source else "ne_nosource"].append((c, key, size))
    missing = [k for k in order if k not in seen]
    if missing:
        bad("%d listed orbits have no certificate (first: %s)" % (len(missing), missing[0]))
    print("certificates valid: %d of %d listed orbits; exact value proved by a closure point: %d" % (n_valid, len(listed), n_exact))
    print("non-empty orbits: %d (tuples %d); empty orbits: %d" % (n_nonempty, tuples_ne, n_valid - n_nonempty))
    cstar = None
    for name in ("all", "nonempty", "ne_nosource", "ne_source"):
        L = stats[name]
        if not L:
            print("%s: none" % name)
            continue
        m = max(x[0] for x in L)
        arg = [x for x in L if x[0] == m]
        print("max certified bound over %s orbits (%d orbits, %d tuples): %s; arg-max orbits %d; first %s"
              % (name, len(L), sum(x[2] for x in L), m, len(arg), min(a[1] for a in arg)))
        if name == "all":
            cstar = m
    print("c* (max over all %d orbits) = %s; c* < 1: %s" % (len(stats["all"]), cstar, cstar is not None and cstar < 1))
    # 3. extremal configuration: V from the definition, its order type, and its orbit's certificate
    pts = []
    with open(cfg_path, encoding="ascii") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            pts.append([frac(x) for x in line.split()])
    if len(pts) != T or any(len(r) != 5 for r in pts):
        bad("extremal configuration is not 4 points of 5 coordinates")
    else:
        insimplex = all(v >= 0 for r in pts for v in r) and all(sum(r) == 1 for r in pts)
        v1, v2 = V_threshold(pts), V_threesets(pts)
        ties = any(len(set(pts[j][i] for j in range(T))) < T for i in range(5))
        rep = ["".join(str(j) for j in sorted(range(T), key=lambda j: -pts[j][i])) for i in range(5)]
        canon = " ".join(canonical(rep))
        print("extremal configuration: in the simplex %s; ties %s; V (threshold form) = %s; V (3-set form) = %s"
              % (insimplex, ties, v1, v2))
        print("extremal configuration: order type %s; canonical %s" % (" ".join(rep), canon))
        if not insimplex or ties or v1 != v2 or v1 != cstar:
            bad("extremal configuration does not attain c* = %s from the definition" % cstar)
        elif canon not in listed or listed[canon][3] != cstar:
            bad("extremal configuration's orbit is not listed with bound c*")
    print("problems: %d" % len(problems))
    ok = (not problems and len(listed) == 4095 and n_valid == 4095 and cstar is not None and cstar < 1)
    print("CERTIFICATES: %s" % ("all valid" if ok else "NOT all valid"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
