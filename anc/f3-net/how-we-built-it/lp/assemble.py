"""Assemble result/orbitsT.txt and result/certsT.json(.gz) from the worker JSONL files, in enumerator order."""
import json, sys, glob, gzip, os
t = int(sys.argv[1]); orbfile = sys.argv[2]; pattern = sys.argv[3]; outdir = sys.argv[4]
recs = {}
for fn in sorted(glob.glob(pattern)):
    for ln in open(fn):
        r = json.loads(ln); recs[' '.join(r['rep'])] = r
order = [ln.split()[:5] for ln in open(orbfile) if ln.strip()]
assert len(order) == len(recs)
lines = ['# rep(5 orders, labels highest->lowest) size realisable source lp_float exact_bound exact_value_proved'
         + (' cyclic' if t == 3 else '')]
out = []
for S in order:
    r = recs[' '.join(S)]
    lines.append(' '.join(S) + f" {r['size']} {int(r['realisable'])} {int(r['source'])} {r['lp_float']:.12f} {r['c']} {int(r['exact_value'])}"
                 + (f" {int(r['cyclic'])}" if t == 3 else ''))
    keep = {k: r[k] for k in ('rep', 'size', 'source', 'realisable', 'c', 'lambda', 'nu', 'mu', 'primal')}
    if r['realisable']:
        keep['witness'] = r['witness']
    else:
        keep['empty_cert'] = r['empty_cert']
    if t == 3:
        keep['cyclic'] = r['cyclic']
    out.append(keep)
open(os.path.join(outdir, f'orbits{t}.txt'), 'w').write('\n'.join(lines) + '\n')
doc = {'t': t, 'convention': 'order string = point labels from highest to lowest coordinate value; type = 5 strings sorted ascending; rep = lex-min over relabellings; piece = rank vector r (0-based position of threshold point in each coordinate string, t = threshold 0); mu[i][q] multiplies g_{i,q} = p[s_i[q]][i] - p[s_i[q+1]][i] (q<t-1), g_{i,t-1} = p[s_i[t-1]][i]',
       'orbits': out}
s = json.dumps(doc, separators=(',', ':'))
fn = os.path.join(outdir, f'certs{t}.json')
if len(s) > 5 * 10 ** 6:
    with gzip.open(fn + '.gz', 'wt') as f: f.write(s)
    print('wrote', fn + '.gz', len(s), 'bytes uncompressed')
else:
    open(fn, 'w').write(s); print('wrote', fn, len(s), 'bytes')
