# REPRODUCE (fresh shell; needs clang and Python 3 with the standard library only; no LP solver, no numpy)

Run every command from the top of a copy of this folder (the folder that holds CLAIM.md); steps 1-8 work inside
./work/. `python3` is any Python 3 (the measurements below used the system Python 3.9 of macOS; the pipeline scripts
call /usr/bin/python3 -I for verify_k4.py themselves). Times were measured on an Apple-silicon Mac (macOS, Apple clang
17) shared with about 12 other busy processes, so an idle machine is faster. Expected outputs are quoted after each
command; "FAILED", "FAIL" or a mismatch anywhere means the step failed.

## 0. Checksums (seconds)

    (cd object && shasum -a 256 -c SHA256SUMS.txt)     # every line ": OK" (28 files)
    (cd check && shasum -a 256 -c SHA256SUMS.txt)      # every line ": OK" (27 files)
    shasum -a 256 -c SHA256SUMS.txt                    # top level: CLAIM.md, PROOF.md, REPRODUCE.md, status/, the two inner sum files
    shasum -a 256 object/orders_n800.txt               # b8a8c4e946918744b9fa350bf8dcbc04c8139776ecad0ea9671368bdb659ab44

## 1. Builds (3.3 s for all)

    mkdir -p work && cd work
    clang -O2 -ffp-contract=off -o enum7 ../check/enum7.c
    for c in cert5w cert5w2 cert5r; do clang -O3 -ffp-contract=off -Wno-deprecated-declarations -o $c ../check/$c.c; done
    clang -O3 -march=native -o cert5r_native ../check/cert5r.c
    clang -O3 -march=native -o cert5_native ../check/cert5.c
    clang -O2 -o hashsum7 ../check/hashsum7.c
    clang -O3 -march=native -Wall -o enum ../check/enum_indep/enum.c
    clang -O3 -o s4check ../check/s4check.c
    clang -O3 -o chk5 ../check/chk5.c
    cp ../check/verify_k4.py .

These builds reproduce the ledgers' certificate streams byte for byte: cert5w and cert5w2 built with
-ffp-contract=off give the run6 ledger sha256 values (step 6 and object/results/join/, column sha_C_match); cert5r
built "clang -O3 -march=native" (the run-1805 build of the run5 census) gives the run5 streams of the 143 ledger rows
tagged cert5r, and cert5 (the full-LP certifier, same build, arguments REPS 990000 36 CERTS) gives those of the 8
untagged early rows m1 = 23, m2 = 24..31 (step 6 and object/results/r5regen/, column regen_match; check/run5regen.py
picks the certifier from the ledger row). FMA contraction changes the floating-point search path, so the
-ffp-contract=off build of cert5r gives other, equally valid certificates with other hashes (check/run5regen.py). Floating point is
used only to FIND certificates; every certificate is checked exactly by verify_k4.py.

## 2. Counts (seconds)

    python3 -I ../check/t2_counts.py 3 4 5          # 0.7 s
      # t=5: labelled no-source 7-tuples=77158029312000 (of (t!)^7=358318080000000); orbits all=703593825 no-source=149502716
    python3 -I ../check/enum_indep/burnside.py 3 4 5   # 1.5 s; separately written
      # t=5 labelled_no_source=77158029312000; t=5 burnside_all_orbits=703593825 burnside_no_source_orbits=149502716
    python3 -I ../check/t1_constants.py             # 2.6 s; the exact constants of the net lemma (PROOF.md 4.1)
      # N=701, theta=1/981400, M=C(707,7)=17004576084168816, s < 1/100129745814019656134400
    python3 -I ../check/t7_ledger_check.py ../object   # 0.1 s; its last line "pyv snapshot: chunk rows=0" is expected:
                                                       # that optional snapshot looks in object/run6/, while the pyv tables
                                                       # are in object/results/pyv/ and are checked by final_check.py (step 8)
      # non-empty chunks: run5=151 run6=798 total=949; duplicate keys=[] (count 0); orbit sum=149502716 (...: True);
      # labelled sum=77158029312000 (...: True). (Its last line "pyv snapshot: chunk rows=0" is unused here: the
      # verification tables are read by final_check.py in step 8.)

## 3. t = 3 and t = 4, complete (seconds)

    python3 -I verify_k4.py 3 99/100 ../object/cert_t3.txt --complete     # 0.1 s
      # lines=7 bad=0 max_bound=171429/200000; completeness: distinct canonical reps 7, orbit-size sum 21000,
      # labelled no-source count 21000, match=True; PASS
    python3 -I verify_k4.py 4 99/100 ../object/cert_t4.txt --complete     # 4 s
      # lines=11800 bad=0 max_bound=912133/1000000; ... 11800, 688128000, 688128000, match=True; PASS
    python3 -I ../check/enum_indep/brute.py 3       # 0.1 s; naive orbit enumeration, separately written
    python3 -I ../check/enum_indep/brute.py 4       # 39 s
      # brute_no_source_orbits=7 / 11800, brute_labelled_no_source=21000 / 688128000

## 4. The product's input: S_4 of the 800-candidate profile and P5 = P7 (PREREG item 5; about a minute)

object/orders_n800.txt: five lines, line i = voter i's order of the candidates 0..799, BEST FIRST; a beats b iff a
precedes b in at least 3 of the 5 orders.

    ./s4check ../object/orders_n800.txt 0 1         # 32 s
      # n=800 arcs=319600 ... pairs where 4-of-7(P7) != 3-of-5(P5): 0 | part 0/1: 4-sets checked=16938959800 without common beater=0
    ./chk5 ../object/orders_n800.txt 4              # 37 s; the run-1714 checker C, a different program
      # voters 5 n 800 unbeaten 0 s2viol 0 s3viol 0 cyc3viol 0 s4viol 0 ...; S1 yes S2 yes S3 yes S4 yes
    python3 -I ../check/t10_p5p7.py ../object/orders_n800.txt    # 0.6 s
      # sha256 b8a8c4e9...ab44; voters 5 candidates 800 all permutations: True; pairs=319600 mismatches=0; PASS

(check/chkdef.c, check/rchk2.c and check/gen.py are the other run-1714 checkers and its positive control; usage in
their headers: `./chkdef FILE part nparts`, `./rchk2 FILE 0 part nparts`, each part printing "s4 0".)

## 5. The two enumerators and the per-chunk comparison (PREREG item 3)

    ./enum7 5 1 0 120 - 1 | ./hashsum7 > enum7_chunks.tsv          # 205 s (181 CPU-s)
      # stderr: t=5 ... orbits=149502716 labelled=77158029312000 nosource_orbits=149502716 ...; lines 149502716
    cmp enum7_chunks.tsv ../object/results/enum/chunks_t5_enum7.tsv && echo ENUM7_IDENTICAL
    ./enum 5 ns e5 2> enum_e5.log                                  # 44 s (30 CPU-s); the independent enumerator
    python3 -I ../check/enum_indep/aggregate.py e5 5 indep_chunks.tsv
    cmp indep_chunks.tsv ../object/results/enum/chunks_t5_indep.tsv && echo INDEP_IDENTICAL

Both tables list per chunk (m1, m2): orbits, labelled sum, hashsum = sum of (i0 + 120 i1 + ... + 120^6 i6) mod 2^64
over the canonical tuples. final_check.py (step 8) compares them chunk by chunk and with the ledgers.

## 6. t = 5 sample path (every program of the full loop on 5 chunks; 5 s)

Three run6 chunks (cert5w mode 2: (11,84); cert5w2 mode 4: (0,113), (1,84)) and two run5 chunks ((14,48), (14,57)).

    mkdir -p sample/run6 sample/join sample/canon sample/r5v
    awk -F'\t' '($1==11&&$2==84)||($1==0&&$2==113)||($1==1&&$2==84)' ../object/run6/done_w*.tsv > sample/run6/done_w0.tsv
    awk -F'\t' '($1==14&&$2==48)||($1==14&&$2==57)||($1==23&&$2==31)' ../object/run5_done_all.tsv > sample/run5_done_all.tsv
    python3 -I ../check/pyverify_all.py 0 1 sample/run6                    # 2.3 s
    python3 -I ../check/joinall.py 0 1 sample/run6 sample/join             # 0.9 s
    python3 -I ../check/canon_all.py 0 1 sample/run5_done_all.tsv sample/run6 sample/canon     # 0.8 s
    python3 -I ../check/run5verify.py 0 1 sample/run5_done_all.tsv ../object/results/r5regen sample/r5v   # 1.1 s
    cat sample/run6/pyv_w0.tsv sample/join/join_w0.tsv sample/canon/canon_w0.tsv sample/r5v/run5verify_w0.tsv

Expected (time column omitted):

    0   113  1     True  1     PASS  57229/62500
    1   84   1596  True  1596  PASS  197369/200000
    11  84   22    True  22    PASS  985717/1000000
    0   113  1     1     1     True  True  ebb5d6f7...  PASS
    1   84   1596  1596  1596  True  True  2d8f53f0...  PASS
    11  84   22    22    22    True  True  fa051a5a...  PASS
    r6  0    113   1     302400     True True 0 0 0 0 0 PASS
    r6  1    84    1596  965260800  True True 0 0 0 0 0 PASS
    r6  11   84    22    13305600   True True 0 0 0 0 0 PASS
    r5  14   48    102   61689600   True True 0 0 0 0 0 PASS
    r5  14   57    2     1209600    True True 0 0 0 0 0 PASS
    14  48   102   True  True  102  PASS  986753/1000000  PASS
    14  57   2     True  True  2    PASS  473689/500000   PASS

(pyv: sha256 of the regenerated certificate file = ledger, verify_k4.py PASS, lines = orbits; join: line counts,
sha True, join True, sha256 of R; canon: lines, size sum, 0 defects; run5verify: regenerated stream = the run-1805
stream, join True, verify lines, PASS.)

## 7. t = 5 in full: the regeneration + verification loop (about 16 CPU-hours; parallel in chunks)

This is the exhaustive re-check of C4(99/100) for t = 5 (PROOF.md Section 3.3). Costs (per-line rates measured in
runs 1805/2246): certifiers about 5,600 CPU-seconds in all (ledger cert seconds run6 3,763 + run5 1,856); enum7
about 3 CPU-minutes for the whole list, paid again by each script (each regenerates its chunks); canonicity about 3 CPU-hours
(0.07 ms/line); the stdlib verification verify_k4.py about 12 CPU-hours (0.3 ms/line). With 4 workers:

    mkdir -p full/pyv full/join full/canon full/r5v
    cp ../object/run6/done_w*.tsv full/pyv/          # pyverify_all.py reads the run6 ledger from its OUTDIR
    for W in 0 1 2 3; do nice -n 10 python3 -I ../check/pyverify_all.py $W 4 full/pyv & done; wait        # ~12 CPU-h
    for W in 0 1 2 3; do nice -n 10 python3 -I ../check/joinall.py $W 4 ../object/run6 full/join & done; wait   # ~1.1 CPU-h
    for W in 0 1 2 3; do nice -n 10 python3 -I ../check/canon_all.py $W 4 ../object/run5_done_all.tsv ../object/run6 full/canon & done; wait   # ~3 CPU-h
    for W in 0 1; do nice -n 10 python3 -I ../check/run5verify.py $W 2 ../object/run5_done_all.tsv ../object/results/r5regen full/r5v & done; wait   # ~0.8 CPU-h

All four scripts are resumable (a restart skips chunks already in their output tables). Then check the fresh tables
with the same final check:

    mkdir -p fresh_obj/run6 fresh_obj/results/pyv fresh_obj/results/join fresh_obj/results/canon fresh_obj/results/run5verify fresh_obj/results/enum
    cp ../object/run5_done_all.tsv fresh_obj/; cp ../object/run6/done_w*.tsv fresh_obj/run6/
    cp full/pyv/pyv_w*.tsv fresh_obj/results/pyv/; cp full/join/join_w*.tsv fresh_obj/results/join/
    cp full/canon/canon_w*.tsv fresh_obj/results/canon/; cp full/r5v/run5verify_w*.tsv fresh_obj/results/run5verify/
    cp enum7_chunks.tsv fresh_obj/results/enum/chunks_t5_enum7.tsv; cp indep_chunks.tsv fresh_obj/results/enum/chunks_t5_indep.tsv
    cp ../object/results/enum/totals_indep.txt fresh_obj/results/enum/
    python3 -I ../check/final_check.py fresh_obj      # last line PASS

Notes. (a) The run5 ledger hashes are sha256 values of run 1805's gzip files (their headers hold a file name and an
mtime), so they cannot be regenerated; object/results/r5regen/ records, per run5 chunk, that the stored gzip file had
the ledger hash and that its decompressed stream (sha256 in column 5) equals a fresh cert5r_native regeneration;
run5verify.py compares the reader's regenerated stream with that column. On a different CPU the -march=native build
may produce other certificates (column stream_sha_match False); they are equally valid if they join R and pass
verify_k4.py, which run5verify.py requires. (b) Instead of the stdlib verification (the 12 CPU-hours), a reader may
check the regenerated certificate files with its own exact checker of the Lemma 2.1 inequalities (for example in C
with exact integer arithmetic over the common denominator), together with the join and canon steps. (c) A random
subset of chunks is a spot check, not the proof.

## 8. The final check of the stored tables (seconds)

    python3 -I ../check/final_check.py ../object     # 0.2 s
      # prints every count it checks ([0] DP, [1] ledgers, [2] verify_k4.py rows, [3] links, [4] completeness,
      # [5] the two enumerators, [summary]) and ends with PASS

final_check.py reads only object/: the ledgers and object/results/ (pyv/: pyverify_all.py; r5verify/:
t13_run5_verify.py; r5regen/: run5regen.py; join/: joinall.py; canon/: canon_all.py; enum/: the two enumerators). It
requires, for each of the 949 non-empty chunks, every applicable row with all its conditions (PROOF.md Section 3.3),
no failing row and no row outside the ledgers, distinct keys, totals 149,502,716 lines and 77,158,029,312,000
labelled (= its own DP), and enum7 = enum-indep on every chunk.

Tables produced with the run-1805 stored files (not in this folder): r5verify/ (t13_run5_verify.py) and the gzip
columns of r5regen/ (run5regen.py). check/run5verify.py is the reader's replacement that needs only this folder
(step 7).
