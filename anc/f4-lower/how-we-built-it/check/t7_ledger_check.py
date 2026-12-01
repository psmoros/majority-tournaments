# t7_ledger_check.py (lens proof-audit): read-only check of the chunk ledgers used by canon_all.py / pyverify_all.py.
# Distinct chunk keys across run5 and run6 (canon_all dedups only by (src, m1, m2), so a key in both ledgers would be
# counted twice), totals vs the independent counts of t2_counts.py, and (optionally) the current pyv tables.
import sys, glob
VF = sys.argv[1]
keys = {}; dup = []; orb = lab = 0; ne = 0
for line in open(VF + '/run5_done_all.tsv'):
    a = line.rstrip('\n').split('\t')
    if len(a) > 7 and a[7] != 'EMPTY' and int(a[2]) > 0:
        k = (int(a[0]), int(a[1]))
        if k in keys: dup.append(('r5', k))
        keys[k] = 'r5'; orb += int(a[2]); lab += int(a[3]); ne += 1
n5 = ne
for fn in sorted(glob.glob(VF + '/run6/done_w*.tsv')):
    for line in open(fn):
        if line.startswith('#'): continue
        a = line.rstrip('\n').split('\t')
        if len(a) > 10 and a[10] != 'EMPTY' and int(a[2]) > 0:
            k = (int(a[0]), int(a[1]))
            if k in keys: dup.append(('r6', k, keys[k]))
            keys[k] = 'r6'; orb += int(a[2]); lab += int(a[3]); ne += 1
print(f'non-empty chunks: run5={n5} run6={ne-n5} total={ne}; duplicate keys={dup[:5]} (count {len(dup)})')
print(f'orbit sum={orb} (expect 149502716: {orb == 149502716}); labelled sum={lab} (expect 77158029312000: {lab == 77158029312000})')
print(f'm1 values: run5={sorted({k[0] for k, s in keys.items() if s == "r5"})} run6={sorted({k[0] for k, s in keys.items() if s == "r6"})}')
# pyv tables as of now (read-only snapshot): rows with all three conditions
rows = {}
for fn in glob.glob(VF + '/run6/pyv_w*.tsv'):
    for line in open(fn):
        x = line.rstrip('\n').split('\t')
        if len(x) < 6: continue
        rows.setdefault((int(x[0]), int(x[1])), []).append(x)
full = sum(1 for k, v in rows.items() if any(r[3] == 'True' and r[5] == 'PASS' and r[4] == r[2] for r in v))
bad = [(k, v) for k, v in rows.items() if not any(r[3] == 'True' and r[5] == 'PASS' and r[4] == r[2] for r in v)]
lines = sum(int(v[0][2]) for k, v in rows.items() if any(r[3] == 'True' and r[5] == 'PASS' and r[4] == r[2] for r in v))
print(f'pyv snapshot: chunk rows={len(rows)}, with sha_match True AND PASS AND verify_lines==orbits: {full} ({lines} lines); others: {bad[:3]}')
