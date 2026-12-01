# canon_all.py (run 2026-11-30-2246, lead session, attempt verify-finish): checklist item A2 for the F(4) >= 6 lead.
# Standard library only. For every non-empty chunk (m1, m2) listed in the run5 ledger (run5_done_all.tsv) and the
# run6 ledger (run6/done_w*.tsv) with index % NW == W: regenerate the chunk's orbit representatives with ./enum7
# (t = 5, 7 coordinates), then check EVERY line:
#   (1) the 7-tuple of permutation indices is sorted and is the canonical form: the lexicographically least sorted
#       tuple over all 120 relabellings of the 5 points;
#   (2) the stated size equals (#distinct relabelled sorted images) * 7! / prod(mult!) (the orbit size under
#       point relabelling x coordinate permutation; coordinate permutations act on the multiset of 7 orders);
#   (3) the type has NO source (a beats b iff a is above b in >= 4 of the 7 coordinates);
#   (4) the 2nd and 3rd entries equal the chunk key (m1, m2), so chunks are disjoint;
#   (5) lines are strictly increasing within the chunk (so distinct);
# and per chunk: line count == the ledger's orbit count, size sum == the ledger's labelled count.
# Output: one row per chunk appended to OUTDIR/canon_wW.tsv:
#   src m1 m2 lines size_sum lines_eq_ledger sizes_eq_ledger bad_canon bad_size bad_source bad_key nonincr PASS|FAIL time
# Resume: chunks already in OUTDIR/canon_w*.tsv are skipped.
# usage: canon_all.py W NW RUN5_TSV RUN6_DIR OUTDIR [DEADLINE_EPOCH]
import sys, os, glob, subprocess, itertools, math, time
W, NW, r5, r6, od = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
deadline = int(sys.argv[6]) if len(sys.argv) > 6 else 0
t, D, K = 5, 7, 4
P = list(itertools.permutations(range(t)))           # P[a] lists the points lowest -> highest
INDEX = {p: n for n, p in enumerate(P)}
REL = [[INDEX[tuple(g[j] for j in P[a])] for a in range(len(P))] for g in P]
POS = [[0] * t for _ in P]                           # POS[a][j] = height of point j in order a (0 = lowest)
for a, p in enumerate(P):
    for h, j in enumerate(p): POS[a][j] = h
F7 = math.factorial(D)
# CODE[a]: base-8 digits, digit (x*t + y) = 1 if point x is above point y in order a; a sum of 7 codes has digits <= 7
CODE = [sum(8 ** (x * t + y) for x in range(t) for y in range(t) if x != y and POS[a][x] > POS[a][y]) for a in range(len(P))]
SH = [[3 * (x * t + y) for y in range(t) if y != x] for x in range(t)]
rows = []
for line in open(r5):
    a = line.rstrip('\n').split('\t')
    if len(a) > 7 and a[7] != 'EMPTY' and int(a[2]) > 0: rows.append(('r5', int(a[0]), int(a[1]), int(a[2]), int(a[3])))
for fn in sorted(glob.glob(r6 + '/done_w*.tsv')):
    for line in open(fn):
        if line.startswith('#'): continue
        a = line.rstrip('\n').split('\t')
        if len(a) > 10 and a[10] != 'EMPTY' and int(a[2]) > 0: rows.append(('r6', int(a[0]), int(a[1]), int(a[2]), int(a[3])))
rows.sort(key=lambda x: (x[1], x[2], x[0]))
done = set()
for fn in glob.glob(od + '/canon_w*.tsv'):
    for line in open(fn):
        x = line.split('\t'); done.add((x[0], int(x[1]), int(x[2])))
out = os.path.join(od, f'canon_w{W}.tsv'); R = os.path.join(od, f'canon_R_{W}.txt')
for n, (src, m1, m2, orb, lab) in enumerate(rows):
    if n % NW != W or (src, m1, m2) in done: continue
    if deadline and time.time() + 0.00015 * orb > deadline: continue
    subprocess.run(['./enum7', '5', '1', str(m1), str(m1 + 1), R, '1', str(m2), str(m2 + 1)], check=True, capture_output=True)
    lines = ssum = bc = bs = bsrc = bk = ni = 0; prev = None
    for line in open(R):
        f = line.split()
        if not f: continue
        idx = tuple(map(int, f[:7])); size = int(f[7])
        imgs = {tuple(sorted([r[x] for x in idx])) for r in REL}
        if list(idx) != sorted(idx) or min(imgs) != idx: bc += 1
        mult = 1
        for v in set(idx): mult *= math.factorial(idx.count(v))
        if len(imgs) * (F7 // mult) != size: bs += 1
        S = sum(CODE[c] for c in idx)
        if any(all((S >> s) & 7 >= K for s in SH[x]) for x in range(t)): bsrc += 1
        if idx[1] != m1 or idx[2] != m2: bk += 1
        if prev is not None and not idx > prev: ni += 1
        prev = idx; lines += 1; ssum += size
    ok = (lines == orb and ssum == lab and bc == bs == bsrc == bk == ni == 0)
    with open(out, 'a') as fo:
        fo.write(f'{src}\t{m1}\t{m2}\t{lines}\t{ssum}\t{lines == orb}\t{ssum == lab}\t{bc}\t{bs}\t{bsrc}\t{bk}\t{ni}\t{"PASS" if ok else "FAIL"}\t{time.strftime("%H:%M:%SZ", time.gmtime())}\n')
    os.remove(R)
