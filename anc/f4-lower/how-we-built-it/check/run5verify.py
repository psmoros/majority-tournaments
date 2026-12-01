# run5verify.py: the reader's regeneration + verification loop for the run5 chunks (the 151 non-empty chunks of
# object/run5_done_all.tsv), using only this folder (the run-1805 stored .gz files are not needed). Standard library only.
# For every non-empty run5 chunk (m1, m2) with index % NW == W:
#   R := ./enum7 5 1 m1 m1+1 R 1 m2 m2+1                       (the chunk's orbit representatives with sizes)
#   C := ./CERT R 990000 36 20 C                               (CERT default cert5r_native, the run-1805 build of cert5r;
#        with no CERT argument the 8 untagged rows m1 = 23, m2 = 24..31 use ./cert5_native R 990000 36 C, the run-1805
#        build of cert5, which made them)
#   (v1) sha256(C) == the stream sha256 of the chunk in object/results/r5regen (the decompressed stored certificate
#        file, whose gzip file has the ledger's sha256); recorded only: a different build may emit other certificates,
#        which are equally valid if (v2) and (v3) hold;
#   (v2) R and C join line by line (the 7 indices and the size of line n of C equal line n of R), lines = ledger orbits;
#   (v3) /usr/bin/python3 -I verify_k4.py 5 99/100 C prints PASS with lines = ledger orbits.
# Output row (OUTDIR/run5verify_wW.tsv): m1 m2 orbits stream_sha_match join_ok verify_lines verdict max_bound PASS|FAIL time
# (PASS needs v2 and v3). Resume: chunks already in OUTDIR/run5verify_w*.tsv are skipped.
# Run from a directory holding the binaries enum7 and CERT and a copy of verify_k4.py (see REPRODUCE.md).
# usage: run5verify.py W NW RUN5_TSV R5REGEN_DIR OUTDIR [CERT]
import sys, os, glob, subprocess, hashlib, re, time
W, NW, r5, rgdir, od = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
cert = sys.argv[6] if len(sys.argv) > 6 else 'cert5r_native'
stream = {}
for fn in glob.glob(os.path.join(rgdir, 'run5regen_w*.tsv')):
    for line in open(fn):
        x = line.split('\t')
        if len(x) > 4: stream[(int(x[0]), int(x[1]))] = x[4]
rows = []
for line in open(r5):
    a = line.rstrip('\n').split('\t')
    if len(a) > 8 and a[7] != 'EMPTY' and int(a[2]) > 0: rows.append(a)
rows.sort(key=lambda a: (int(a[0]), int(a[1])))
done = set()
for fn in glob.glob(os.path.join(od, 'run5verify_w*.tsv')):
    for line in open(fn):
        x = line.split('\t'); done.add((int(x[0]), int(x[1])))
out = os.path.join(od, f'run5verify_w{W}.tsv')
R, C = os.path.join(od, f'rv_R_{W}.txt'), os.path.join(od, f'rv_C_{W}.txt')
for n, a in enumerate(rows):
    m1, m2, orb = int(a[0]), int(a[1]), int(a[2])
    if n % NW != W or (m1, m2) in done: continue
    subprocess.run(['./enum7', '5', '1', str(m1), str(m1 + 1), R, '1', str(m2), str(m2 + 1)], check=True, capture_output=True)
    if len(sys.argv) <= 6 and not (len(a) > 12 and a[12] == 'cert5r'):
        # the 8 untagged early run5 rows (m1 = 23, m2 = 24..31) were made by cert5 (full LP; args REPS CN SM0 CERTS)
        subprocess.run(['./cert5_native', R, '990000', '36', C], check=True, capture_output=True)
    else:
        subprocess.run(['./' + cert, R, '990000', '36', '20', C], check=True, capture_output=True)
    cb = open(C, 'rb').read()
    sm = hashlib.sha256(cb).hexdigest() == stream.get((m1, m2), '-')
    rl = [x.split() for x in open(R, 'rb').read().splitlines() if x.strip()]
    cl = [x.split(b'|') for x in cb.splitlines() if x.strip()]
    join = len(rl) == len(cl) == orb and all(len(r) == 8 and len(c) >= 3 and c[0].split() == r[:7] and c[1].strip() == r[7] for r, c in zip(rl, cl))
    v = subprocess.run(['/usr/bin/python3', '-I', 'verify_k4.py', '5', '99/100', C], capture_output=True, text=True).stdout
    vl = re.search(r'lines=(\d+)', v); mb = re.search(r'max_bound=(\S+)', v)
    vpass = v.strip().endswith('PASS'); vlines = int(vl.group(1)) if vl else -1
    ok = join and vpass and vlines == orb
    with open(out, 'a') as fo:
        fo.write(f'{m1}\t{m2}\t{orb}\t{sm}\t{join}\t{vlines}\t{"PASS" if vpass else "FAIL"}\t{mb.group(1) if mb else "-"}\t{"PASS" if ok else "FAIL"}\t{time.strftime("%H:%M:%SZ", time.gmtime())}\n')
    os.remove(R); os.remove(C)
