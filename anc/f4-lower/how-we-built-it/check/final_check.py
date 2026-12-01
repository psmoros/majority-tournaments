# final_check.py: the final, mechanical check of the t = 5 census tables of this claim folder (PREREG items 1-3).
# Python standard library only (fractions, itertools, math, glob, os, sys). Reads only files under OBJECT (default: object):
#   OBJECT/run5_done_all.tsv, OBJECT/run6/done_w*.tsv            the two census ledgers (run 1805)
#   OBJECT/results/pyv/pyv_w*.tsv            pyverify_all.py rows   (run6: regenerate, sha256 vs ledger, verify_k4.py)
#   OBJECT/results/r5verify/*.tsv            t13_run5_verify.py rows (run5: stored .gz sha256 vs ledger, verify_k4.py)
#   OBJECT/results/r5regen/run5regen_w*.tsv  run5regen.py rows      (run5: .gz sha256, stream sha256, fresh regeneration, join)
#   OBJECT/results/run5verify/run5verify_w*.tsv  run5verify.py rows (run5, reader's route: regenerate, join, verify_k4.py);
#                                            if present it replaces r5verify + r5regen as the run5 requirement
#   OBJECT/results/canon/canon_w*.tsv        canon_all.py rows      (all chunks: canonical, no-source, size, key, increasing)
#   OBJECT/results/join/join_w*.tsv          joinall.py rows        (run6: sha256 of C vs ledger, C joins R line by line)
#   OBJECT/results/enum/chunks_t5_enum7.tsv  enum7 per chunk (hashsum7.c); chunks_t5_indep.tsv, totals_indep.txt (enum-indep)
# It asserts, for EVERY non-empty ledger chunk (151 run5 + 798 run6 expected):
#   run6: a pyv row with sha True, PASS, verify_lines = orbits, max_bound <= 99/100; a join PASS row (sha True, join True,
#         lines_R = lines_C = orbits); a canon PASS row (src r6, lines = orbits, size sum = labelled, 0 defects);
#   run5: an r5verify row with sha True, PASS, verify_lines = orbits, max_bound <= 99/100; an r5regen PASS row (gz sha
#         True, regeneration = stored stream, join True, lines = orbits); a canon PASS row (src r5, as above);
#   all:  chunk keys pairwise distinct across both ledgers; every row of every table is consistent (no FAIL row, no row
#         for a chunk outside the ledgers); totals: canon lines = verified lines = ledger orbits = 149,502,716 = the
#         enum-indep no-source orbit count; canon size sum = ledger labelled sum = 77,158,029,312,000 = the labelled
#         no-source count computed HERE by an independent DP; enum7 = enum-indep on every chunk (orbits, labelled,
#         hashsum) and enum7 = ledgers on every chunk (orbits, labelled).
# Prints every count it checks and ends with the single word PASS or FAIL (exit status 0 or 1).
# usage: python3 -I check/final_check.py [OBJECT]
import sys, os, glob, itertools, math
from fractions import Fraction

OBJ = sys.argv[1] if len(sys.argv) > 1 else 'object'
RES = os.path.join(OBJ, 'results')
C = Fraction(99, 100)
EXP_ORBITS, EXP_LAB, EXP_R5, EXP_R6 = 149502716, 77158029312000, 151, 798
fails = []


def fail(msg):
    fails.append(msg)
    print('  FAIL:', msg)


def table(pattern):
    """yield (file, line number, fields) for every non-empty, non-comment line of the files matching pattern"""
    files = sorted(glob.glob(os.path.join(OBJ, pattern)))
    if not files:
        fail(f'no file matches {pattern}')
    for fn in files:
        with open(fn) as f:
            for n, line in enumerate(f, 1):
                if line.strip() and not line.startswith('#'):
                    yield fn, n, line.rstrip('\n').split('\t')


def keystr(keys):
    keys = sorted(keys)
    out, cur = [], ''
    for k in keys:
        s = f'{k[0]},{k[1]}'
        if len(cur) + len(s) + 1 > 110:
            out.append(cur); cur = ''
        cur = (cur + ' ' + s).strip()
    if cur:
        out.append(cur)
    return '\n      '.join(out) if out else '(none)'


def frac(s):
    try:
        return Fraction(s)
    except (ValueError, ZeroDivisionError):
        return None


# ---------------------------------------------------------------- 0. independent DP for the labelled counts
def labelled_nosource(t, D=7, K=4):
    """number of t-point types in D coordinates (D-tuples of orders) with no source; a source is unique, so
    #(with source) = t * #(label 0 is a source); DP over coordinates on the counters 'label 0 is above b'."""
    inc = {}
    for p in itertools.permutations(range(t)):          # p lists the labels from lowest to highest
        pos = {j: q for q, j in enumerate(p)}
        v = tuple(int(pos[0] > pos[b]) for b in range(1, t))
        inc[v] = inc.get(v, 0) + 1
    st = {tuple([0] * (t - 1)): 1}
    for _ in range(D):
        nx = {}
        for s, m in st.items():
            for v, w in inc.items():
                k = tuple(a + b for a, b in zip(s, v))
                nx[k] = nx.get(k, 0) + m * w
        st = nx
    src0 = sum(m for s, m in st.items() if all(c >= K for c in s))
    tot = sum(st.values())
    assert tot == math.factorial(t) ** D
    return tot - t * src0, tot


print(f'final_check.py on {OBJ}/')
print('[0] independent DP (labelled no-source 7-tuples, 4-of-7 majority)')
for t in (3, 4, 5):
    ns, tot = labelled_nosource(t)
    print(f'    t={t}: {ns:,} of {tot:,}')
N5, _ = labelled_nosource(5)
if N5 != EXP_LAB:
    fail(f'DP labelled count {N5} != {EXP_LAB}')

# ---------------------------------------------------------------- 1. ledgers
print('[1] census ledgers')
r5, r6, dup = {}, {}, []
n5rows = n5empty = 0
for fn, n, a in table('run5_done_all.tsv'):
    n5rows += 1
    try:
        if len(a) <= 8 or a[7] == 'EMPTY' or int(a[2]) == 0:
            n5empty += 1; continue
        k = (int(a[0]), int(a[1])); orb, lab = int(a[2]), int(a[3])
        if k in r5: dup.append(k)
        r5[k] = (orb, lab, a[8])
        if not (a[7] == f'PASS:{orb}' and int(a[4]) == orb and a[5] == '0' and int(a[6]) <= 990000):
            fail(f'run5 ledger row {k}: in-run status not clean ({a[4:8]})')
    except (ValueError, IndexError):
        fail(f'malformed run5 ledger line {fn}:{n}')
n6rows = n6empty = 0
for fn, n, a in table('run6/done_w*.tsv'):
    n6rows += 1
    try:
        if len(a) <= 10 or a[10] == 'EMPTY' or int(a[2]) == 0:
            n6empty += 1; continue
        k = (int(a[0]), int(a[1])); orb, lab = int(a[2]), int(a[3])
        if k in r6 or k in r5: dup.append(k)
        r6[k] = (orb, lab, a[9], a[14] if len(a) > 14 else 'cert5w:2:160')
        if not (int(a[4]) == orb and a[5] == '0' and a[6] == '0' and int(a[7]) <= 990000 and a[8] == 'OK'):
            fail(f'run6 ledger row {k}: in-run status not clean ({a[4:9]})')
    except (ValueError, IndexError):
        fail(f'malformed run6 ledger line {fn}:{n}')
allk = dict((k, ('r5',) + v) for k, v in r5.items())
allk.update((k, ('r6',) + v[:3]) for k, v in r6.items())
lorb = sum(v[1] for v in allk.values()); llab = sum(v[2] for v in allk.values())
gens = {}
for v in r6.values():
    gens[v[3]] = gens.get(v[3], 0) + 1
print(f'    run5 rows {n5rows} (empty {n5empty}), non-empty chunks {len(r5)} (expected {EXP_R5}); m1 values {sorted({k[0] for k in r5})}')
print(f'    run6 rows {n6rows} (empty {n6empty}), non-empty chunks {len(r6)} (expected {EXP_R6}); m1 values {sorted({k[0] for k in r6})}')
print(f'    run6 certifier per row: {dict(sorted(gens.items()))}')
print(f'    duplicate non-empty keys: {len(dup)}; distinct non-empty chunks: {len(allk)}')
print(f'    ledger orbit sum {lorb:,} (expected {EXP_ORBITS:,}); ledger labelled sum {llab:,} (DP {N5:,})')
if len(r5) != EXP_R5: fail(f'run5 non-empty chunks {len(r5)} != {EXP_R5}')
if len(r6) != EXP_R6: fail(f'run6 non-empty chunks {len(r6)} != {EXP_R6}')
if dup: fail(f'duplicate chunk keys: {keystr(dup)}')
if lorb != EXP_ORBITS: fail(f'ledger orbit sum {lorb} != {EXP_ORBITS}')
if llab != N5: fail(f'ledger labelled sum {llab} != DP {N5}')


# ---------------------------------------------------------------- helper for the per-chunk tables
def check_table(name, pattern, want, ok_row, nfields, keycols=(0, 1)):
    """want: dict key -> ledger data for the chunks this table must cover. ok_row(key, fields) -> '' or a reason.
    Returns dict key -> fields of the (all-passing) rows."""
    got, bad, extra, malformed = {}, {}, set(), 0
    nrows = 0
    for fn, n, a in table(pattern):
        nrows += 1
        try:
            if len(a) < nfields: raise ValueError
            k = (int(a[keycols[0]]), int(a[keycols[1]]))
        except (ValueError, IndexError):
            malformed += 1; fail(f'{name}: malformed line {fn}:{n}'); continue
        if k not in want:
            extra.add(k); continue
        why = ok_row(k, a)
        if why:
            bad[k] = why
        else:
            got.setdefault(k, a)
    passing = {k: v for k, v in got.items() if k not in bad}
    missing = set(want) - set(got) - set(bad)
    print(f'    {name}: rows {nrows}; chunks required {len(want)}; with a passing row {len(passing)}; '
          f'failing {len(bad)}; missing {len(missing)}; rows outside the ledgers {len(extra)}; malformed {malformed}')
    if bad:
        fail(f'{name}: {len(bad)} chunks with a failing row: ' + '; '.join(f'{k}: {w}' for k, w in sorted(bad.items())[:20]))
    if missing:
        fail(f'{name}: {len(missing)} chunks missing:\n      {keystr(missing)}')
    if extra:
        fail(f'{name}: rows for chunks outside the ledgers: {keystr(extra)}')
    return passing


maxb = Fraction(0)


def bound_ok(s):
    global maxb
    b = frac(s)
    if b is None: return False
    maxb = max(maxb, b)
    return b <= C


# ---------------------------------------------------------------- 2. verification (verify_k4.py) rows
print('[2] certificate verification by verify_k4.py (Python fractions, no LP solver)')


def pyv_ok(k, a):  # m1 m2 orbits sha_match verify_lines verdict max_bound time
    orb = r6[k][0]
    if int(a[2]) != orb: return f'orbits {a[2]} != ledger {orb}'
    if a[3] != 'True': return 'sha_match not True'
    if a[5] != 'PASS': return 'verdict not PASS'
    if int(a[4]) != orb: return f'verify_lines {a[4]} != orbits {orb}'
    if not bound_ok(a[6]): return f'max_bound {a[6]} not <= 99/100'
    return ''


def r5v_ok(k, a):  # m1 m2 orbits sha_match verify_lines verdict max_bound
    orb = r5[k][0]
    if int(a[2]) != orb: return f'orbits {a[2]} != ledger {orb}'
    if a[3] != 'True': return 'sha_match not True'
    if a[5] != 'PASS': return 'verdict not PASS'
    if int(a[4]) != orb: return f'verify_lines {a[4]} != orbits {orb}'
    if not bound_ok(a[6]): return f'max_bound {a[6]} not <= 99/100'
    return ''


def r5f_ok(k, a):  # run5verify.py: m1 m2 orbits stream_sha_match join_ok verify_lines verdict max_bound PASS|FAIL time
    orb = r5[k][0]
    if int(a[2]) != orb: return f'orbits {a[2]} != ledger {orb}'
    if a[4] != 'True': return 'join not True'
    if a[6] != 'PASS' or a[8] != 'PASS': return 'verdict not PASS'
    if int(a[5]) != orb: return f'verify_lines {a[5]} != orbits {orb}'
    if not bound_ok(a[7]): return f'max_bound {a[7]} not <= 99/100'
    return ''


# run5 route: the reader's fresh loop (results/run5verify/ from run5verify.py: regenerate, join, verify_k4.py) if that
# folder exists; otherwise the stored-file route (results/r5verify/ from t13_run5_verify.py plus results/r5regen/).
FRESH5 = bool(glob.glob(os.path.join(RES, 'run5verify', 'run5verify_w*.tsv')))
print(f'    run5 route: {"fresh regeneration (results/run5verify)" if FRESH5 else "stored files (results/r5verify + results/r5regen)"}')
pyv = check_table('run6 pyv (pyverify_all.py)', 'results/pyv/pyv_w*.tsv', r6, pyv_ok, 7)
if FRESH5:
    r5f = check_table('run5 run5verify (run5verify.py)', 'results/run5verify/run5verify_w*.tsv', r5, r5f_ok, 9)
    print(f'    run5verify rows whose certificate stream equals the run-1805 stream (recorded, not required): '
          f'{sum(a[3] == "True" for a in r5f.values())} of {len(r5f)}')
    r5v = {k: [a[0], a[1], a[2], a[3], a[5]] for k, a in r5f.items()}
else:
    r5v = check_table('run5 r5verify (t13_run5_verify.py)', 'results/r5verify/*.tsv', r5, r5v_ok, 7)
vlines = sum(int(a[4]) for a in pyv.values()) + sum(int(a[4]) for a in r5v.values())
print(f'    verified certificate lines {vlines:,} (run6 {sum(int(a[4]) for a in pyv.values()):,} + run5 '
      f'{sum(int(a[4]) for a in r5v.values()):,}); required {EXP_ORBITS:,}; largest bound {maxb} (= {float(maxb):.6f})')
if vlines != EXP_ORBITS: fail(f'verified lines {vlines} != {EXP_ORBITS}')

# ---------------------------------------------------------------- 3. links: C = the ledger's file, C joins R
print('[3] links (certified tuples = enumerated tuples; certificate files = ledger files)')


def join_ok(k, a):  # m1 m2 orbits lines_R lines_C sha_C_match join_ok sha_R verdict time
    orb = r6[k][0]
    if int(a[2]) != orb or int(a[3]) != orb or int(a[4]) != orb: return f'line counts {a[2:5]} != orbits {orb}'
    if a[5] != 'True': return 'sha_C_match not True'
    if a[6] != 'True': return 'join not True'
    if a[8] != 'PASS': return 'verdict not PASS'
    return ''


def r5g_ok(k, a):  # m1 m2 orbits gz_sha_match stream_sha regen_match join_ok lines verdict time
    orb = r5[k][0]
    if int(a[2]) != orb or int(a[7]) != orb: return f'line counts {a[2]},{a[7]} != orbits {orb}'
    if a[3] != 'True': return 'gz_sha_match not True'
    if a[5] != 'True': return 'regen_match not True'
    if a[6] != 'True': return 'join not True'
    if a[8] != 'PASS': return 'verdict not PASS'
    return ''


jn = check_table('run6 join (joinall.py)', 'results/join/join_w*.tsv', r6, join_ok, 9)
if FRESH5:
    r5g = r5v                     # the join of run5 is inside run5verify.py (column join_ok, required above)
    print('    run5 join: inside run5verify.py (checked in [2])')
else:
    r5g = check_table('run5 regen+join (run5regen.py)', 'results/r5regen/run5regen_w*.tsv', r5, r5g_ok, 9)

# ---------------------------------------------------------------- 4. completeness (Lemma 3.2 (i)-(v))
print('[4] completeness: canonical, no-source, orbit size, key, strictly increasing; totals')


def canon_ok(k, a):  # src m1 m2 lines size_sum lines_eq sizes_eq bad_canon bad_size bad_source bad_key nonincr verdict time
    src, orb, lab = allk[k][0], allk[k][1], allk[k][2]
    if a[0] != src: return f'src {a[0]} != {src}'
    if int(a[3]) != orb: return f'lines {a[3]} != orbits {orb}'
    if int(a[4]) != lab: return f'size sum {a[4]} != labelled {lab}'
    if a[5] != 'True' or a[6] != 'True': return 'ledger equality flags not True'
    if any(x != '0' for x in a[7:12]): return f'defect counts {a[7:12]}'
    if a[12] != 'PASS': return 'verdict not PASS'
    return ''


can = check_table('canon (canon_all.py)', 'results/canon/canon_w*.tsv', allk, canon_ok, 13, keycols=(1, 2))
corb = sum(int(a[3]) for a in can.values()); clab = sum(int(a[4]) for a in can.values())
print(f'    canon lines {corb:,} (required {EXP_ORBITS:,}); canon size sum {clab:,} (required = DP {N5:,})')
if corb != EXP_ORBITS: fail(f'canon lines {corb} != {EXP_ORBITS}')
if clab != N5: fail(f'canon size sum {clab} != DP {N5}')

# ---------------------------------------------------------------- 5. two enumerators
print('[5] enum7 vs the independent enumerator (enum-indep), per chunk')


def load_chunks(path, skip_header):
    d = {}
    p = os.path.join(RES, 'enum', path)
    if not os.path.exists(p):
        fail(f'missing {p}'); return d
    for n, line in enumerate(open(p), 1):
        if not line.strip() or line.startswith('#') or (skip_header and line.startswith('m1')): continue
        a = line.split()
        try:
            k = (int(a[0]), int(a[1]))
            if k in d: fail(f'{path}: duplicate chunk {k}')
            d[k] = (int(a[2]), int(a[3]), int(a[4]))
        except (ValueError, IndexError):
            fail(f'{path}: malformed line {n}')
    return d


e7 = load_chunks('chunks_t5_enum7.tsv', False)
ei = load_chunks('chunks_t5_indep.tsv', True)
diff = sorted(k for k in set(e7) | set(ei) if e7.get(k) != ei.get(k))
led = sorted(k for k in set(e7) | set(allk) if (e7.get(k) or (None, None))[:2] != ((allk[k][1], allk[k][2]) if k in allk else (None, None)))
t7 = [sum(v[i] for v in e7.values()) for i in range(3)]
ti = [sum(v[i] for v in ei.values()) for i in range(3)]
print(f'    enum7 chunks {len(e7)}, totals orbits {t7[0]:,} labelled {t7[1]:,} hashsum {t7[2] % 2**64}')
print(f'    enum-indep chunks {len(ei)}, totals orbits {ti[0]:,} labelled {ti[1]:,} hashsum {ti[2] % 2**64}')
print(f'    chunks where enum7 != enum-indep (orbits, labelled, hashsum): {len(diff)}')
print(f'    chunks where enum7 != ledgers (orbits, labelled): {len(led)}')
if diff: fail(f'enum7 != enum-indep on {len(diff)} chunks: {keystr(diff)}')
if led: fail(f'enum7 != ledgers on {len(led)} chunks: {keystr(led)}')
if len(e7) != EXP_R5 + EXP_R6 or len(ei) != EXP_R5 + EXP_R6: fail('enumerator chunk counts != 949')
if t7[0] != EXP_ORBITS or ti[0] != EXP_ORBITS: fail('enumerator orbit totals != 149502716')
if t7[1] != N5 or ti[1] != N5: fail('enumerator labelled totals != DP')
tot_ok = False
tp = os.path.join(RES, 'enum', 'totals_indep.txt')
if os.path.exists(tp):
    for line in open(tp):
        a = line.split()
        if a and a[0] == '5' and len(a) >= 4:
            print(f'    enum-indep totals file, t=5: no-source orbits {int(a[1]):,}, labelled {int(a[2]):,}, hashsum {a[3]}')
            tot_ok = (int(a[1]) == EXP_ORBITS and int(a[2]) == N5 and int(a[3]) == ti[2] % 2**64 == t7[2] % 2**64)
if not tot_ok: fail('enum-indep totals file missing or not equal to the per-chunk totals / DP')

# ---------------------------------------------------------------- verdict
print(f'[summary] chunks {len(allk)} = run5 {len(r5)} + run6 {len(r6)}; fully passing: '
      f'run6 {len(set(r6) & set(pyv) & set(jn) & set(can))}, run5 {len(set(r5) & set(r5v) & set(r5g) & set(can))}; '
      f'failed conditions {len(fails)}')
print('PASS' if not fails else 'FAIL')
sys.exit(0 if not fails else 1)
