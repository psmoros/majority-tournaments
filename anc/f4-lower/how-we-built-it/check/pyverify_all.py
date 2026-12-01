# pyverify_all.py (k4-speed): resumable full stdlib-Python verification of the run6 census (the PREREG verifier).
# For every non-empty chunk of OUTDIR/done_w*.tsv with index % NW == W: regenerate (enum7 + the certifier named in
# the row), require sha256(file) == recorded hash, run verify_k4.py 5 99/100 on every line, append one line to
# OUTDIR/pyv_wW.tsv (m1 m2 orbits sha_match verify_lines verify_result max_bound time). Resume: skips chunks already
# in pyv_w*.tsv. usage: pyverify_all.py W NW OUTDIR [DEADLINE_EPOCH]     (~0.3 ms per orbit per worker; ~12 CPU-hours for run6)
import sys, os, glob, subprocess, hashlib, re, time
W, NW, od = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
# optional DEADLINE_EPOCH: a chunk is started only if now + 0.0006 s * orbits < deadline (no orphaned children)
deadline = int(sys.argv[4]) if len(sys.argv) > 4 else 0
rows = []
for fn in sorted(glob.glob(od + '/done_w*.tsv')):
    for line in open(fn):
        if line.startswith('#'): continue
        a = line.rstrip('\n').split('\t')
        if a[10] != 'EMPTY': rows.append(a)
rows.sort(key=lambda a: (int(a[0]), int(a[1])))
done = set()
for fn in glob.glob(od + '/pyv_w*.tsv'):
    for line in open(fn): x = line.split('\t'); done.add((int(x[0]), int(x[1])))
out = os.path.join(od, f'pyv_w{W}.tsv'); R = os.path.join(od, f'pyv_R_{W}.txt'); C = os.path.join(od, f'pyv_C_{W}.txt')
for n, a in enumerate(rows):
    m1, m2 = int(a[0]), int(a[1])
    if n % NW != W or (m1, m2) in done: continue
    if deadline and time.time() + 0.0006 * int(a[2]) > deadline: continue
    b, mode, pool = (a[14] if len(a) > 14 else 'cert5w:2:160').split(':')
    subprocess.run(['./enum7', '5', '1', str(m1), str(m1 + 1), R, '1', str(m2), str(m2 + 1)], check=True, capture_output=True)
    subprocess.run(['./' + b, R, '990000', '36', '20', mode, pool, C], check=True, capture_output=True)
    h = hashlib.sha256(open(C, 'rb').read()).hexdigest()
    v = subprocess.run(['/usr/bin/python3', '-I', 'verify_k4.py', '5', '99/100', C], capture_output=True, text=True).stdout
    vl = re.search(r'lines=(\d+)', v); mb = re.search(r'max_bound=(\S+)', v)
    open(out, 'a').write(f'{m1}\t{m2}\t{a[2]}\t{h == a[9]}\t{vl.group(1) if vl else -1}\t{"PASS" if v.strip().endswith("PASS") else "FAIL"}\t{mb.group(1) if mb else "-"}\t{time.strftime("%H:%M:%SZ", time.gmtime())}\n')
    os.remove(C); os.remove(R)
