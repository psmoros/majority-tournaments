#!/bin/bash
# totals.sh: final totals of results.tsv against the requirements.
cd "$(dirname "$0")"
python3 -I - <<'PY'
from fractions import Fraction as F
rows=[l.rstrip('\n').split('\t') for l in open('results.tsv')]
ok={}
for r in rows:
    if r[8]=='PASS': ok[(r[0],r[1])]=r
ch=[l.split('\t') for l in open('chunks.tsv')]
miss=[(c[0],c[1]) for c in ch if (c[0],c[1]) not in ok]
lines=sum(int(r[2]) for r in ok.values()); size=sum(int(r[3]) for r in ok.values())
mb=max((F(r[4]) for r in ok.values()), default=F(0))
fails=sum(r[8]!='PASS' for r in rows)
print(f'chunks passed {len(ok)} of {len(ch)}; rows not PASS in results.tsv: {fails}; missing: {len(miss)} {miss[:5]}')
print(f'lines {lines:,} (required 149,502,716: {lines==149502716})')
print(f'size sum {size:,} (my N_5 = 77,158,029,312,000: {size==77158029312000})')
print(f'largest bound {mb} = {float(mb):.6f} (<= 99/100: {mb<=F(99,100)})')
PY
