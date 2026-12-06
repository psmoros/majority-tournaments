#!/usr/bin/env python3
"""compare.py -- second program. Tabulates DONE lines of fp7 runs: orderly (out/out_*) vs labelled (out/lab_*)."""
import glob, re, sys
def parse(fn):
    for l in open(fn):
        if l.startswith('DONE'):
            t = l.split()
            d = {'structure': t[2], 'theta': t[3].split('=')[1], 'NX': t[4].split('=')[1], 'mode': t[5].split('=')[1]}
            for i in range(7, len(t) - 1, 2):
                d[t[i]] = int(t[i + 1])
            return d
    return None
th = sys.argv[1] if len(sys.argv) > 1 else '599_700'
rows = {}
for fn in sorted(glob.glob('out/out_N*_th%s_w0of1.txt' % th)):
    d = parse(fn)
    if d: rows.setdefault(d['structure'], {})['ord'] = d
for fn in sorted(glob.glob('out/lab_N*_th%s.txt' % th)):
    d = parse(fn)
    if d: rows.setdefault(d['structure'], {})['lab'] = d
tot = {}
print('%-14s %3s %12s %12s %14s %8s %6s %6s | %12s %14s %14s %s' % ('structure', 'NX', 'rowset_orbs', 'inst_orbits', 'labelled_sum', 'pass', 'fail', 'undec', 'lab_orbits', 'lab_sum', 'lab_valid', 'agree'))
for s in sorted(rows, key=lambda s: (sum(map(int, s.split(','))), s)):
    o = rows[s].get('ord'); l = rows[s].get('lab')
    if not o: continue
    N = sum(map(int, s.split(',')))
    for k in ('instance_orbits', 'pass', 'fail', 'undecided'):
        tot[(N, k)] = tot.get((N, k), 0) + o[k]
    ag = '-'
    if l:
        ag = 'yes' if (l['instance_orbits'] == o['instance_orbits'] and l['labelled_orbit_sum'] == o['labelled_orbit_sum'] == l['valid_seen'] and l['fail'] == o['fail']) else 'NO'
    print('%-14s %3s %12d %12d %14d %8d %6d %6d | %12s %14s %14s %s' % (s, o['NX'], o['nonsingular_rowsets'], o['instance_orbits'], o['labelled_orbit_sum'], o['pass'], o['fail'], o['undecided'],
          l['instance_orbits'] if l else '-', l['labelled_orbit_sum'] if l else '-', l['valid_seen'] if l else '-', ag))
for N in (5, 6, 7):
    if (N, 'instance_orbits') in tot:
        print('TOTAL N=%d instance_orbits %d pass %d fail %d undecided %d' % (N, tot[(N, 'instance_orbits')], tot[(N, 'pass')], tot[(N, 'fail')], tot[(N, 'undecided')]))
