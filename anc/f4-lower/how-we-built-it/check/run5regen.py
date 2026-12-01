# run5regen.py (run 2026-11-30-2246, lead session, attempt verify-finish): closes proof-audit finding G13 (the run5
# ledger hashes are sha256 of .gz files, whose headers hold a file name and mtime, so they cannot be reproduced by
# regeneration). Standard library only. For every non-empty run5 chunk (m1, m2) of RUN5_TSV with index % NW == W:
#   (g1) sha256 of the stored file STORE/c_m1_m2.txt.gz equals the ledger's sha256 (it is the file run 1805 verified);
#   (g2) the decompressed stored stream has sha256 S;
#   (g3) a fresh regeneration (./enum7, then ./cert5r R 990000 36 20 C, or ./cert5 R 990000 36 C for the 8 untagged rows, as runs/2026-11-30-1805's census5_driver.py
#        ran it, with the run-1805 build "clang -O3 -march=native -o cert5r_native cert5r.c": FMA contraction changes the float path, so the -ffp-contract=off build gives other, equally valid certificates) has sha256 equal to S (so the run5 certificates are regenerable and their stream hash is S);
#   (g4) R and C join line by line (7 indices and size of line n of C equal line n of R), lines = ledger orbits.
# Output row (OUTDIR/run5regen_wW.tsv): m1 m2 orbits gz_sha_match stream_sha regen_match join_ok lines PASS|FAIL time
# usage: run5regen.py W NW RUN5_TSV STORE OUTDIR
import sys, os, gzip, subprocess, hashlib, time, glob
W, NW, r5, store, od = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
rows = []
for line in open(r5):
    a = line.rstrip('\n').split('\t')
    if len(a) > 8 and a[7] != 'EMPTY' and int(a[2]) > 0: rows.append(a)
rows.sort(key=lambda a: (int(a[0]), int(a[1])))
done = set()
for fn in glob.glob(od + '/run5regen_w*.tsv'):
    for line in open(fn):
        x = line.split('\t'); done.add((int(x[0]), int(x[1])))
out = os.path.join(od, f'run5regen_w{W}.tsv')
R, C = os.path.join(od, f'r5_R_{W}.txt'), os.path.join(od, f'r5_C_{W}.txt')
for n, a in enumerate(rows):
    m1, m2, orb = int(a[0]), int(a[1]), int(a[2])
    if n % NW != W or (m1, m2) in done: continue
    gz = os.path.join(store, f'c_{m1}_{m2}.txt.gz')
    graw = open(gz, 'rb').read()
    gmatch = hashlib.sha256(graw).hexdigest() == a[8]
    stream = gzip.decompress(graw); S = hashlib.sha256(stream).hexdigest()
    subprocess.run(['./enum7', '5', '1', str(m1), str(m1 + 1), R, '1', str(m2), str(m2 + 1)], check=True, capture_output=True)
    # certifier from the ledger row: rows tagged 'cert5r' (13th field) were made by cert5r; the 8 untagged early m1 = 23
    # rows were made by cert5 (the full LP, run 1805 k4-census), whose arguments are REPS CN SM0 CERTS
    if len(a) > 12 and a[12] == 'cert5r': cmd = ['./cert5r_native', R, '990000', '36', '20', C]
    else: cmd = ['./cert5_native', R, '990000', '36', C]
    subprocess.run(cmd, check=True, capture_output=True)
    cb = open(C, 'rb').read()
    rmatch = hashlib.sha256(cb).hexdigest() == S
    rl = [x.split() for x in open(R, 'rb').read().splitlines() if x.strip()]
    cl = [x.split(b'|') for x in cb.splitlines() if x.strip()]
    join = len(rl) == len(cl) == orb and all(len(r) == 8 and len(c) >= 3 and c[0].split() == r[:7] and c[1].strip() == r[7] for r, c in zip(rl, cl))
    ok = gmatch and rmatch and join
    with open(out, 'a') as fo:
        fo.write(f'{m1}\t{m2}\t{orb}\t{gmatch}\t{S}\t{rmatch}\t{join}\t{len(cl)}\t{"PASS" if ok else "FAIL"}\t{time.strftime("%H:%M:%SZ", time.gmtime())}\n')
    os.remove(R); os.remove(C)
