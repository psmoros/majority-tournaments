# t10_p5p7.py (lens proof-audit): Lemma 6.1 on the actual 1714 profile (read-only). Lines of orders_n800.txt list
# candidates BEST FIRST ("a beats b iff a precedes b in at least 3 of the 5 orders", 1714 CLAIM.md). P7 = P5 + sigma +
# reverse(sigma), sigma = 0,1,...,799 best first. Checks: each line is a permutation of 0..799; for all pairs the
# 4-of-7 tournament of P7 equals the 3-of-5 tournament of P5; prints sha256 of the file.
import sys, hashlib, itertools
fn = sys.argv[1]; raw = open(fn, 'rb').read(); print('sha256', hashlib.sha256(raw).hexdigest())
P5 = [list(map(int, l.split())) for l in raw.decode().splitlines() if l.strip()]
n = len(P5[0]); print('voters', len(P5), 'candidates', n, 'all permutations:', all(sorted(o) == list(range(n)) for o in P5))
sigma = list(range(n)); P7 = P5 + [sigma, sigma[::-1]]
pos5 = [[0] * n for _ in P5]; pos7 = [[0] * n for _ in P7]
for k, o in enumerate(P5):
    for q, w in enumerate(o): pos5[k][w] = q
for k, o in enumerate(P7):
    for q, w in enumerate(o): pos7[k][w] = q
mism = 0; pairs = 0
for a, b in itertools.combinations(range(n), 2):
    pairs += 1
    c5 = sum(1 for k in range(5) if pos5[k][a] < pos5[k][b]); c7 = sum(1 for k in range(7) if pos7[k][a] < pos7[k][b])
    if (c5 >= 3) != (c7 >= 4) or c7 != c5 + 1: mism += 1
print(f'pairs={pairs} mismatches={mism}'); print('PASS' if mism == 0 else 'FAIL')
