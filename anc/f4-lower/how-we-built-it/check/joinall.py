# joinall.py (run 2026-11-30-2246, lead session, attempt verify-finish): closes the R/C link gap found by lenses
# proof-audit (finding G8) and breaker-proof (finding F1). Standard library only; streaming (O(1) memory); resumable.
# Based on attempts/proof-audit/code/joincheck.py (same checks), rewritten to stream, resume and respect a deadline.
# For every non-empty run6 chunk (m1, m2) of RUN6_DIR/done_w*.tsv with index % NW == W: regenerate R (./enum7) and C
# (the certifier and mode named in the ledger row, exactly as pyverify_all.py does), then check
#   (j1) sha256(C) == the ledger's sha256 (so C is byte-identical to the file pyverify_all.py verified with verify_k4.py),
#   (j2) R and C have the same number of non-empty lines, equal to the ledger's orbit count, and for every n the 7
#        indices and the size of line n of C (fields before the 2nd '|') equal line n of R (so the certified types are
#        exactly the enumerated types that canon_all.py checked, in the same order),
# and record sha256(R). Output row (OUTDIR/join_wW.tsv):
#   m1 m2 orbits lines_R lines_C sha_C_match join_ok sha_R PASS|FAIL time
# usage: joinall.py W NW RUN6_DIR OUTDIR [DEADLINE_EPOCH]
import sys, os, glob, subprocess, hashlib, time
W, NW, r6, od = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
deadline = int(sys.argv[5]) if len(sys.argv) > 5 else 0
rows = []
for fn in sorted(glob.glob(r6 + '/done_w*.tsv')):
    for line in open(fn):
        if line.startswith('#'): continue
        a = line.rstrip('\n').split('\t')
        if len(a) > 10 and a[10] != 'EMPTY': rows.append(a)
rows.sort(key=lambda a: (int(a[0]), int(a[1])))
done = set()
for fn in glob.glob(od + '/join_w*.tsv'):
    for line in open(fn):
        x = line.split('\t'); done.add((int(x[0]), int(x[1])))
out = os.path.join(od, f'join_w{W}.tsv')
R, C = os.path.join(od, f'jn_R_{W}.txt'), os.path.join(od, f'jn_C_{W}.txt')
for n, a in enumerate(rows):
    m1, m2, orb = int(a[0]), int(a[1]), int(a[2])
    if n % NW != W or (m1, m2) in done: continue
    if deadline and time.time() + 0.00006 * orb > deadline: continue
    b, mode, pool = (a[14] if len(a) > 14 else 'cert5w:2:160').split(':')
    subprocess.run(['./enum7', '5', '1', str(m1), str(m1 + 1), R, '1', str(m2), str(m2 + 1)], check=True, capture_output=True)
    subprocess.run(['./' + b, R, '990000', '36', '20', mode, pool, C], check=True, capture_output=True)
    hc, hr = hashlib.sha256(), hashlib.sha256()
    nr = nc = 0; join = True
    with open(R, 'rb') as fr, open(C, 'rb') as fc:
        for lc in fc:
            hc.update(lc)
            if not lc.strip(): continue
            nc += 1
            lr = fr.readline()
            while lr and not lr.strip():
                hr.update(lr); lr = fr.readline()
            if not lr: join = False; continue
            hr.update(lr); nr += 1
            r = lr.split(); c = lc.split(b'|')
            if len(r) != 8 or len(c) < 3 or c[0].split() != r[:7] or c[1].strip() != r[7]: join = False
        for lr in fr:
            hr.update(lr)
            if lr.strip(): nr += 1; join = False
    shc = hc.hexdigest() == a[9]
    ok = shc and join and nr == nc == orb
    with open(out, 'a') as fo:
        fo.write(f'{m1}\t{m2}\t{orb}\t{nr}\t{nc}\t{shc}\t{join}\t{hr.hexdigest()}\t{"PASS" if ok else "FAIL"}\t{time.strftime("%H:%M:%SZ", time.gmtime())}\n')
    os.remove(R); os.remove(C)
