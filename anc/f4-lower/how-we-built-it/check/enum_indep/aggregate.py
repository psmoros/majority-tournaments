"""aggregate.py -- lens enum-indep: merge per-m1 chunk files of enum.c into totals.

usage: python -I aggregate.py WORKDIR_T T [CHUNKS_OUT]
Checks that every m1 in 0..t!-1 has its file m1_XXX.tsv (complete run), sums
orbits, labelled sizes and hashsums (mod 2^64), and optionally writes the
per-(m1,m2) chunk table sorted by (m1, m2).
"""
import math, os, sys

work, t = sys.argv[1], int(sys.argv[2])
out = sys.argv[3] if len(sys.argv) > 3 else None
n = math.factorial(t)
rows = []
missing = [m1 for m1 in range(n) if not os.path.exists(os.path.join(work, "m1_%03d.tsv" % m1))]
if missing:
    print("INCOMPLETE: missing m1 chunks", missing)
    sys.exit(1)
for m1 in range(n):
    with open(os.path.join(work, "m1_%03d.tsv" % m1)) as f:
        for line in f:
            a = line.split()
            r = tuple(int(x) for x in a)
            assert r[0] == m1
            rows.append(r)
rows.sort()
keys = [(r[0], r[1]) for r in rows]
assert len(keys) == len(set(keys))
orb = sum(r[2] for r in rows)
lab = sum(r[3] for r in rows)
hsh = sum(r[4] for r in rows) % (1 << 64)
print(f"t={t} chunks={len(rows)} orbits={orb} labelled_sum={lab} hashsum_mod_2^64={hsh}")
if out:
    with open(out, "w") as f:
        f.write("m1\tm2\torbits\tlabelled_sum\thashsum\n")
        for r in rows:
            f.write("%d\t%d\t%d\t%d\t%d\n" % r)
