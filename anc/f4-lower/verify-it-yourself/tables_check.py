"""tables_check.py -- consistency of the stored t = 5 result tables with the two census ledgers (object/PROOF.md
Section 3.3, steps S1-S5). Written for this package; Python standard library only, exact integers and Fractions.

usage: python3 -I tables_check.py OBJECT_DIR

This does NOT re-check the t = 5 certificates themselves (149,502,716 lines, about 19 GB when regenerated): that is
the claim folder's REPRODUCE.md step 7 (how-we-built-it/REPRODUCE.md). It checks that the stored record is complete
and self-consistent:
  ledgers  object/run5_done_all.tsv and object/run6/done_w*.tsv: non-empty chunks (m1, m2) pairwise distinct across
           both ledgers, 151 + 798 = 949, every non-empty row clean (all inputs resolved, 0 unresolved, in-run bound
           <= 990000/10^6, in-run status PASS/OK); orbit total 149,502,716; labelled total = N_5 = 77,158,029,312,000,
           which this program computes itself by the same DP as certcheck.py;
  canon    results/canon: exactly one row per non-empty chunk, ledger tag (r5/r6) right, lines = ledger orbits, size
           sum = ledger labelled count, both equality flags True, 0 defects, verdict PASS;
  pyv      results/pyv (run6 chunks): one row each; orbits = ledger; sha_match True; verify_lines = orbits; PASS;
           max_bound <= 99/100;
  join     results/join (run6): one row each; orbits = lines_R = lines_C = ledger orbits; sha_C_match True;
           join_ok True; PASS;
  r5verify results/r5verify (run5): one row each; orbits = ledger; sha_match True; verify_lines = orbits; PASS;
           max_bound <= 99/100;
  r5regen  results/r5regen (run5): one row each; orbits = lines = ledger; gz_sha_match, regen_match, join_ok True;
           PASS;
  enum     results/enum: the two enumerators' per-chunk tables agree with each other on every chunk (orbits,
           labelled, hashsum) and with the ledgers on every non-empty chunk; totals_indep.txt's t = 5 row gives the
           same totals.
No row may refer to a chunk outside the ledgers. Last line PASS or FAIL.
"""
import glob
import os
import sys
from fractions import Fraction

sys.dont_write_bytecode = True   # no __pycache__ in the package folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certcheck import labelled_nosource  # noqa: E402

EXP_R5, EXP_R6, EXP_ORB = 151, 798, 149502716
C = Fraction(99, 100)
problems = []


def bad(msg):
    if len(problems) < 30:
        print('  PROBLEM: ' + msg)
    problems.append(msg)


def rows(pattern):
    for fn in sorted(glob.glob(pattern)):
        with open(fn, encoding='ascii') as f:
            for n, line in enumerate(f, 1):
                line = line.rstrip('\n')
                if not line.strip() or line.startswith('#') or line.startswith('m1\t'):
                    continue
                yield os.path.relpath(fn, OBJ), n, line.split('\t')


OBJ = sys.argv[1] if len(sys.argv) > 1 else 'object'
N5 = labelled_nosource(5)
print(f'N_5 (DP of certcheck.py) = {N5:,}')

# ---------------------------------------------------------------- ledgers
r5, r6 = {}, {}
for fn, n, a in rows(os.path.join(OBJ, 'run5_done_all.tsv')):
    try:
        if len(a) < 9 or a[7] == 'EMPTY' or int(a[2]) == 0:
            continue
        k, orb, lab = (int(a[0]), int(a[1])), int(a[2]), int(a[3])
        if k in r5:
            bad(f'run5 ledger: duplicate chunk {k}')
        r5[k] = (orb, lab)
        if not (a[7] == f'PASS:{orb}' and int(a[4]) == orb and a[5] == '0' and int(a[6]) <= 990000):
            bad(f'run5 ledger row {k} not clean: {a[4:8]}')
    except ValueError:
        bad(f'malformed line {fn}:{n}')
for fn, n, a in rows(os.path.join(OBJ, 'run6', 'done_w*.tsv')):
    try:
        if len(a) < 11 or a[10] == 'EMPTY' or int(a[2]) == 0:
            continue
        k, orb, lab = (int(a[0]), int(a[1])), int(a[2]), int(a[3])
        if k in r6:
            bad(f'run6 ledger: duplicate chunk {k}')
        r6[k] = (orb, lab)
        if not (int(a[4]) == orb and a[5] == '0' and a[6] == '0' and int(a[7]) <= 990000 and a[8] == 'OK'):
            bad(f'run6 ledger row {k} not clean: {a[4:9]}')
    except ValueError:
        bad(f'malformed line {fn}:{n}')
both = set(r5) & set(r6)
if both:
    bad(f'chunks in both ledgers: {sorted(both)[:5]}')
allk = dict(r5)
allk.update(r6)
lorb = sum(v[0] for v in allk.values())
llab = sum(v[1] for v in allk.values())
print(f'ledgers: run5 non-empty chunks {len(r5)} (expected {EXP_R5}), run6 {len(r6)} (expected {EXP_R6}), '
      f'together {len(allk)}')
print(f'ledgers: orbit total {lorb:,} (expected {EXP_ORB:,}); labelled total {llab:,} (N_5 {N5:,})')
if len(r5) != EXP_R5 or len(r6) != EXP_R6 or len(allk) != EXP_R5 + EXP_R6:
    bad('chunk counts differ from 151 + 798 = 949')
if lorb != EXP_ORB:
    bad('ledger orbit total differs')
if llab != N5:
    bad('ledger labelled total differs from N_5')


def le_c(s):
    try:
        return Fraction(s) <= C
    except (ValueError, ZeroDivisionError):
        return False


def table(name, pattern, want, nf, check):
    seen = {}
    nrows = 0
    for fn, n, a in rows(os.path.join(OBJ, 'results', pattern)):
        nrows += 1
        if len(a) != nf:
            bad(f'{name}: {fn}:{n} has {len(a)} fields, expected {nf}')
            continue
        try:
            off = 1 if name == 'canon' else 0
            k = (int(a[off]), int(a[off + 1]))
            if k not in want:
                bad(f'{name}: row for chunk {k} outside the expected ledger chunks')
                continue
            if k in seen:
                bad(f'{name}: second row for chunk {k}')
            seen[k] = a
            why = check(k, a)
            if why:
                bad(f'{name}: chunk {k}: {why}')
        except ValueError:
            bad(f'{name}: malformed {fn}:{n}')
    missing = set(want) - set(seen)
    if missing:
        bad(f'{name}: {len(missing)} chunks without a row, e.g. {sorted(missing)[:3]}')
    print(f'{name}: rows {nrows}; chunks required {len(want)}; covered {len(seen)}; missing {len(missing)}')
    return seen


def canon_ok(k, a):  # src m1 m2 lines size_sum lines_eq sizes_eq bad_canon bad_size bad_source bad_key nonincr verdict time
    orb, lab = allk[k]
    if a[0] != ('r5' if k in r5 else 'r6'):
        return f'ledger tag {a[0]}'
    if int(a[3]) != orb or int(a[4]) != lab:
        return f'lines/size {a[3]}/{a[4]} != ledger {orb}/{lab}'
    if a[5] != 'True' or a[6] != 'True' or a[7:12] != ['0'] * 5 or a[12] != 'PASS':
        return f'flags {a[5:13]}'
    return ''


def pyv_ok(k, a):  # m1 m2 orbits sha_match verify_lines verdict max_bound time
    orb = r6[k][0]
    if int(a[2]) != orb or int(a[4]) != orb:
        return f'orbits/verify_lines {a[2]}/{a[4]} != {orb}'
    if a[3] != 'True' or a[5] != 'PASS' or not le_c(a[6]):
        return f'flags {a[3:7]}'
    return ''


def join_ok(k, a):  # m1 m2 orbits lines_R lines_C sha_C_match join_ok sha_R verdict time
    orb = r6[k][0]
    if not (int(a[2]) == int(a[3]) == int(a[4]) == orb):
        return f'line counts {a[2:5]} != {orb}'
    if a[5] != 'True' or a[6] != 'True' or a[8] != 'PASS' or len(a[7]) != 64:
        return f'flags {a[5:9]}'
    return ''


def r5v_ok(k, a):  # m1 m2 orbits sha_match verify_lines verdict max_bound
    orb = r5[k][0]
    if int(a[2]) != orb or int(a[4]) != orb:
        return f'orbits/verify_lines {a[2]}/{a[4]} != {orb}'
    if a[3] != 'True' or a[5] != 'PASS' or not le_c(a[6]):
        return f'flags {a[3:7]}'
    return ''


def r5g_ok(k, a):  # m1 m2 orbits gz_sha_match stream_sha regen_match join_ok lines verdict time
    orb = r5[k][0]
    if int(a[2]) != orb or int(a[7]) != orb:
        return f'line counts {a[2]}/{a[7]} != {orb}'
    if a[3] != 'True' or a[5] != 'True' or a[6] != 'True' or a[8] != 'PASS' or len(a[4]) != 64:
        return f'flags {a[3:9]}'
    return ''


canon = table('canon', 'canon/canon_w*.tsv', allk, 14, canon_ok)
pyv = table('pyv', 'pyv/pyv_w*.tsv', r6, 8, pyv_ok)
join = table('join', 'join/join_w*.tsv', r6, 10, join_ok)
r5v = table('r5verify', 'r5verify/*.tsv', r5, 7, r5v_ok)
r5g = table('r5regen', 'r5regen/run5regen_w*.tsv', r5, 10, r5g_ok)

clines = sum(int(a[3]) for a in canon.values())
csize = sum(int(a[4]) for a in canon.values())
vlines = sum(int(a[4]) for a in pyv.values()) + sum(int(a[4]) for a in r5v.values())
maxb = max([Fraction(a[6]) for a in pyv.values()] + [Fraction(a[6]) for a in r5v.values()] or [Fraction(0)])
print(f'canon: lines {clines:,}, size sum {csize:,}; verified certificate lines (pyv + r5verify) {vlines:,}; '
      f'largest certificate bound {maxb}')
if clines != EXP_ORB or vlines != EXP_ORB or csize != N5:
    bad('table totals differ from 149,502,716 lines / N_5')
if maxb > C:
    bad('a certificate bound exceeds 99/100')

# ---------------------------------------------------------------- enumerators
enum = {}
for name, pat in (('enum7', 'chunks_t5_enum7.tsv'), ('indep', 'chunks_t5_indep.tsv')):
    d = {}
    for fn, n, a in rows(os.path.join(OBJ, 'results', 'enum', pat)):
        try:
            d[(int(a[0]), int(a[1]))] = (int(a[2]), int(a[3]), int(a[4]))
        except (ValueError, IndexError):
            bad(f'enum: malformed {fn}:{n}')
    enum[name] = d
diff = sum(1 for k in set(enum['enum7']) | set(enum['indep']) if enum['enum7'].get(k) != enum['indep'].get(k))
nonempty = {k: v for k, v in enum['enum7'].items() if v[0] > 0}
led = sum(1 for k in set(nonempty) | set(allk) if (nonempty.get(k) or (0, 0))[:2] != allk.get(k, (0, 0)))
print(f'enum: enum7 chunks {len(enum["enum7"])}, indep chunks {len(enum["indep"])}; chunks where they differ {diff}; '
      f'non-empty chunks where enum7 != ledgers {led}')
if diff or led or len(enum['enum7']) == 0:
    bad('enumerator tables disagree')
tot = None
for line in open(os.path.join(OBJ, 'results', 'enum', 'totals_indep.txt'), encoding='ascii'):
    a = line.split()
    if a and a[0] == '5':
        tot = (int(a[1]), int(a[2]))
print(f'enum: totals_indep.txt t = 5: {tot}')
if tot != (EXP_ORB, N5):
    bad('totals_indep.txt t = 5 row differs')

print(f'problems: {len(problems)}')
print('PASS' if not problems else 'FAIL')
sys.exit(0 if not problems else 1)
