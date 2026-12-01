# t13_run5_verify.py (lens proof-audit): fresh standard-library verification of the stored run5 certificates (run 1805,
# k4-census/code/run5/c_m1_m2.txt.gz), PREREG item 1 for the run5 part: sha256(.gz) == ledger, then
# /usr/bin/python3 -I verify_k4.py 5 99/100 on the decompressed stream; row: m1 m2 orbits sha_match verify_lines verdict max_bound
# usage: t13_run5_verify.py W NW LEDGER CERTDIR OUT        (resumable: skips chunks already in OUT)
import sys, os, gzip, hashlib, subprocess, re
W, NW, ledger, certdir, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
rows = [a for a in (l.rstrip('\n').split('\t') for l in open(ledger)) if len(a) > 8 and a[7] != 'EMPTY' and int(a[2]) > 0]
done = set()
if os.path.exists(out): done = {tuple(l.split('\t')[:2]) for l in open(out)}
tmp = f'run5_tmp_{W}.txt'
for n, a in enumerate(rows):
    if n % NW != W or (a[0], a[1]) in done: continue
    raw = open(os.path.join(certdir, f'c_{a[0]}_{a[1]}.txt.gz'), 'rb').read()
    sh = hashlib.sha256(raw).hexdigest() == a[8]
    open(tmp, 'wb').write(gzip.decompress(raw))
    v = subprocess.run(['/usr/bin/python3', '-I', 'verify_k4.py', '5', '99/100', tmp], capture_output=True, text=True).stdout
    vl = re.search(r'lines=(\d+)', v); mb = re.search(r'max_bound=(\S+)', v)
    with open(out, 'a') as fo:
        fo.write(f'{a[0]}\t{a[1]}\t{a[2]}\t{sh}\t{vl.group(1) if vl else -1}\t{"PASS" if v.strip().endswith("PASS") else "FAIL"}\t{mb.group(1) if mb else "-"}\n')
    os.remove(tmp)
