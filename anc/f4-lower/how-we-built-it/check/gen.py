"""gen.py -- lens sat-select. Tie-broken simplex grid G_N = {a in Z^5: a>=0, sum a = N} (ABKKW 2006 net; folder 0811
net-designer rule u2): voter i ranks by a_i (larger first), ties by the integer key 815 a_{i+1} + 2257 a_{i+2} + 218 a_{i+3}
(indices mod 5, smaller key first).  Optional: a subset file of points (one 'a b c d e' per line) to restrict to.
Usage: gen.py N OUT [subset_pts_file]   writes OUT (5 lines of 0-based ids, best first) and OUT.pts (line v = point v)."""
import sys, itertools
N = int(sys.argv[1]); out = sys.argv[2]
pts = [a + (N - sum(a),) for a in itertools.product(range(N + 1), repeat=4) if sum(a) <= N]
if len(sys.argv) > 3:
    keep = set(tuple(map(int, l.split())) for l in open(sys.argv[3]) if l.strip())
    assert all(sum(p) == N for p in keep)
    pts = [p for p in pts if p in keep]
    assert len(pts) == len(keep), 'subset point not in grid'
with open(out, 'w') as f:
    for i in range(5):
        key = lambda v: (-pts[v][i], 815 * pts[v][(i + 1) % 5] + 2257 * pts[v][(i + 2) % 5] + 218 * pts[v][(i + 3) % 5])
        o = sorted(range(len(pts)), key=key)
        ks = [key(v) for v in o]
        assert len(set(ks)) == len(ks), 'tie left'
        f.write(' '.join(map(str, o)) + '\n')
with open(out + '.pts', 'w') as f:
    for p in pts: f.write(' '.join(map(str, p)) + '\n')
print('N', N, 'n', len(pts))
