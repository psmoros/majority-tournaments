# RUN IT YOURSELF: the computations behind F(10) >= 8 (Theorem 1.5 of the note; Propositions 6.5 and 7.5)

Every command is run from this folder (`f10-lower/`) in a fresh shell (zsh or bash) on a machine with a C compiler
(the expected outputs were made on macOS with Apple clang 17.0.0, arm64). Commands are written out one by one (no
loops; zsh does not word-split "$a"). Outputs of the re-run go to a folder `out/`; each is compared with the shipped
copy in `check/expected/`. Times are wall-clock times of the original runs on a heavily loaded machine (one core per
process, nice -n 10); memory is below 10 MB per process.

Python: the scripts use only the standard library. Set PY to a Python 3 interpreter once (the expected outputs were
produced with Python 3.13; any Python 3.10+ should do; -I -B keeps the user site and `__pycache__` out):

    PY=python3
    mkdir -p out

## 0. Checksums (1 s), from the folder one level up
    (cd .. && shasum -a 256 -c SHA256SUMS | grep -v ': OK$')
expected: no output.

## 1. Build the first program (5 s)
    ./check/build.sh
expected last line: `BUILD OK Apple clang version 17.0.0 (clang-1700.6.4.2)` (another clang prints its own version;
the one compiler warning is "unused function 'cmpint'"). Flags: clang -O2 -Wall -DN=5|6|7 -lm (check/build.sh).

## 2. Arithmetic of the proof of Theorem 1.5 (1 s)
    $PY -I -B check/arith10.py > out/out_arith10.txt
    cmp out/out_arith10.txt check/expected/out_arith10.txt
expected: no output from cmp; the last line of out/out_arith10.txt is `ARITH10 OK` (theta = 599/700, delta = 1299/700 <
13/7, kappa = 15199/1400, beta = 15199/15200, 43/25 - theta = 121/140 < 1).

## 3. Finite step (F1): C(4, 43/25) (Proposition 6.5) and its controls (5 s each)
    $PY -I -B check/cfail.py 4 43 25 2000 > out/out_cfail_4_43_25.txt
    cmp out/out_cfail_4_43_25.txt check/expected/out_cfail_4_43_25.txt
expected: no output; last line `t=4 tau=43/25 K=2000: cases 10 x intervals 2000; failures 0; min slack 143203/16000000
(0.008950) at (2, [2], Fraction(1999, 2000))`.
    $PY -I -B check/cfail.py 4 17 10 2000 > out/out_cfail_4_17_10.txt
    cmp out/out_cfail_4_17_10.txt check/expected/out_cfail_4_17_10.txt
    $PY -I -B check/cfail.py 4 27 16 2000 > out/out_cfail_4_27_16.txt
    cmp out/out_cfail_4_27_16.txt check/expected/out_cfail_4_27_16.txt
expected: no output; the last lines report `failures 46` (tau = 17/10) and `failures 109` (tau = 27/16). These two are
controls: they must fail.

## 4. Finite steps (F2), (F3), (F4): FP*(5, 6, 7; 599/700), every block structure (Proposition 7.5)
## (2-6 min on a lightly loaded machine; about 5 CPU-minutes in all)
    ./check/run_fp.sh out 599 700 2 5 k10 5 4,1 3,2 3,1,1 2,2,1 2,1,1,1 1,1,1,1,1
    ./check/run_fp.sh out 599 700 2 6 k10 6 5,1 4,2 4,1,1 3,3 3,2,1 3,1,1,1 2,2,2 2,2,1,1 2,1,1,1,1 1,1,1,1,1,1
    ./check/run_fp.sh out 599 700 2 7 k10 7 6,1 5,2 5,1,1 4,3 4,2,1 4,1,1,1 3,3,1 3,2,2 3,2,1,1 3,1,1,1,1 2,2,2,1 2,2,1,1,1
    ./check/run_fp.sh out 599 700 2 7 k10 2,1,1,1,1,1
    ./check/run_fp.sh out 599 700 2 7 k10 1,1,1,1,1,1,1
(the last two are the slow ones, about 70-120 s each; the five commands may run in parallel in separate shells).
Each prints one line per structure ending in `unres 0 failcand 0 ...`. Then
    ./check/summarize.sh out k10 5 6 7 > out/summary_k10.txt
    diff out/summary_k10.txt check/expected/summary_k10.txt
    wc -c < out/k10_bad.txt
Every structure must have covered all its work units (lo = 0 and hi = the unit count printed on its START line):
    grep -h START out/k10_N*_prog_*.txt | awk '{split($8,a,"="); split($9,b,"="); split($10,c,"="); if (a[2]!=c[2] || b[2]!=0) n++} END {print "units mismatches:", n+0, "of", NR}'
expected: `units mismatches: 0 of 33`; and from the diff and wc above: no output from diff, and 0 from wc. The three
TOTAL lines of the summary are
`TOTAL N=5 structures_done 7 missing 0 matrices 2353 pairs 28267 valid 94 cert 0 allcert 94 extrachecks 0 unres 0 failcand 0`
`TOTAL N=6 structures_done 11 missing 0 matrices 369198 pairs 17923728 valid 9934 cert 6930 allcert 9759 extrachecks 6930 unres 0 failcand 0`
`TOTAL N=7 structures_done 15 missing 0 matrices 147471153 pairs 41091521508 valid 4380644 cert 4380644 allcert 0 extrachecks 0 unres 0 failcand 0`

Fields of a DONE line: `filtered` = complete sequences dropped by the filter of Lemma 7.3 (c); `matrices` = complete
sequences that survive it; `pairs` = (matrix, cap vector) pairs; `valid` = instances; `allcert` = instances certified
with all active cut sets imposed at once; `extrachecks` = memberships tested for single choices of the further cut
sets, `cert` = certified memberships among them (for N = 7: certified instances); `unres`, `failcand` = memberships
not certified (they must be 0).

## 5. Controls (they must fail; about 1.5-3 min each for N = 7, 1 s for N = 5, 6)
    ./check/run_fp.sh out 499 700 2 7 ctrl499 1,1,1,1,1,1,1
expected: `... valid 3051867 cert 3051855 unres 0 failcand 12 ...`
    ./check/run_fp.sh out 524 700 2 7 ctrl524 1,1,1,1,1,1,1
expected: `... valid 3036718 cert 3036717 unres 0 failcand 1 ...` (the instance with seven rows of Remark 7.7)
    ./check/run_fp.sh out 419 700 2 5 ctrl419 1,1,1,1,1
expected: `... valid 87 cert 2083 unres 0 failcand 22 allcert 77 extrachecks 2105 ...` (21 of the 22 lines are the
instance O_5: rows 15 23 27 29 30, caps 3)
    ./check/run_fp.sh out 466 700 2 6 ctrl466 1,1,1,1,1,1
expected: `... valid 8444 cert 52863 unres 0 failcand 86 allcert 7014 extrachecks 52949 ...` (7 of the 86 lines are the
instance O_6: rows 31 47 55 59 61 62, caps 4)
Exact re-decision of the N = 7 control failures:
    $PY -I -B check/lowobj7.py out/ctrl499_bad.txt > out/out_lowobj7_ctrl499.txt
    cmp out/out_lowobj7_ctrl499.txt check/expected/out_lowobj7_ctrl499.txt
    $PY -I -B check/lowobj7.py out/ctrl524_bad.txt > out/out_lowobj7_ctrl524.txt
    cmp out/out_lowobj7_ctrl524.txt check/expected/out_lowobj7_ctrl524.txt
expected: no output from cmp; both files end with `LARGEST exact failure threshold: theta* = 3/4 (0.750000), ...
[instance [31, 47, 79, 115, 117, 121, 126] caps [3, 3, 3, 3, 3, 3, 3]]` (the instance of Remark 7.7).

## 6. Exact FR at (10,7): evidence for Remark 5.6, not a proof step (2 s)
    $PY -I -B check/frrand7.py 10 1000 100 7 > out/out_frrand7_k10.txt
    cmp out/out_frrand7_k10.txt check/expected/out_frrand7_k10.txt
expected: no output (with Python 3.13; another Python version may draw other random types, and then the two lines must
still read `certificate/bound failures 0` and `failures 0, max FR 35/38, number with FR = c_7: 100`). Expected lines:
`k=10 t=7 D=19: 1000 random strict types, certificate/bound failures 0, max FR 62991760/68906141 (0.914168) vs c_7 = 35/38 (0.921053)`
`k=10: 100 Borda-balanced types (rank sums all 76), failures 0, max FR 35/38, number with FR = c_7: 100`
(FR(s) is the value of the linear programme min{1.u : u >= 0, A u >= k 1}; c_7 = k/V = 35/38.)

## 7. Scan of the re-run (1 s)
    grep -l -E 'FAILED|DIFFER|Traceback|MISSING' out/*.txt
expected: no output (the controls' bad files contain FAILCAND lines, which this pattern does not match).

## 8. Second program (check/second/; written separately)
All commands from this folder, in bash or zsh. The drivers are bash scripts (run them with bash). Times are for a
lightly loaded machine.

    mkdir -p out2/out out2/cert
    cc -O2 -Wall -o out2/fp7 check/second/fp7.c

FP*(5, 599/700) with 2 further rows and FP*(6, 599/700) with 1 further row (seconds), every structure:

    cd out2 && bash ../check/second/run_list.sh 599 700 2 1 1 0 600 1,1,1,1,1 2,1,1,1 2,2,1 3,1,1 3,2 4,1 5 > log_N5.txt; cd ..
    cd out2 && bash ../check/second/run_list.sh 599 700 1 1 1 0 600 1,1,1,1,1,1 2,1,1,1,1 2,2,1,1 2,2,2 3,1,1,1 3,2,1 3,3 4,1,1 4,2 5,1 6 > log_N6.txt; cd ..

FP*(7, 599/700), every structure ((1^7) about 2-4 CPU-min, (2,1^5) about 2 CPU-min, the rest under 1 min):

    cd out2 && bash ../check/second/run_list.sh 599 700 0 1 1 0 2400 5,1,1 4,2,1 3,3,1 3,2,2 4,3 5,2 6,1 7 4,1,1,1 3,2,1,1 2,2,2,1 3,1,1,1,1 > log_N7small.txt; cd ..
    cd out2 && bash ../check/second/run_list.sh 599 700 0 1 1 0 2400 2,1,1,1,1,1 2,2,1,1,1 > log_N7big.txt; cd ..
    cd out2 && bash ../check/second/run_list.sh 599 700 0 1 1 0 2400 1,1,1,1,1,1,1 > log_N7one.txt; cd ..

run_list.sh calls ./fp7 inside out2/ and writes out2/out/out_N*_th599_700_w0of1.txt and out2/cert/cert_*.txt.
Compare the counts (every field before "elapsed") of each DONE line with the shipped copy (bash):

    diff <(grep -h DONE out2/out/*.txt | sed 's/ elapsed.*//' | sort) <(grep -h DONE check/second/expected/out/out_N*_th599_700_w0of1.txt | sed 's/ elapsed.*//' | sort)

expected: no output (33 identical lines, "fail 0" and "undecided 0" on every one). The instance orbits add up to 87
(N = 5), 7064 (N = 6) and 2529587 (N = 7).

Exact re-check of the certificates (Python fractions; the shipped certificates in check/second/cert/, the three large
N = 7 files gzipped; or the ones just written to out2/cert/). Small structures (seconds to minutes):

    python3 -I -B check/second/verify7.py 1,1,1,1,1 599 700 2 check/second/cert/cert_N5_11111_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 2,1,1,1 599 700 2 check/second/cert/cert_N5_2111_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 2,2,1 599 700 2 check/second/cert/cert_N5_221_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 1,1,1,1,1,1 599 700 1 check/second/cert/cert_N6_111111_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 2,1,1,1,1 599 700 1 check/second/cert/cert_N6_21111_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 2,2,1,1 599 700 1 check/second/cert/cert_N6_2211_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 2,2,2 599 700 1 check/second/cert/cert_N6_222_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 3,1,1,1 599 700 1 check/second/cert/cert_N6_3111_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 3,1,1,1,1 599 700 0 check/second/cert/cert_N7_31111_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 2,2,2,1 599 700 0 check/second/cert/cert_N7_2221_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 3,2,1,1 599 700 0 check/second/cert/cert_N7_3211_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 3,2,2 599 700 0 check/second/cert/cert_N7_322_th599_700_w0of1.txt
    python3 -I -B check/second/verify7.py 3,3,1 599 700 0 check/second/cert/cert_N7_331_th599_700_w0of1.txt

Large structures (gunzip a copy first; 0.3-0.7 GB memory per part; tens of minutes each on a loaded machine):

    gunzip -c check/second/cert/cert_N7_22111_th599_700_w0of1.txt.gz > out2/c22111.txt
    python3 -I -B check/second/verify7.py 2,2,1,1,1 599 700 0 out2/c22111.txt
    gunzip -c check/second/cert/cert_N7_211111_th599_700_w0of1.txt.gz > out2/c211111.txt
    python3 -I -B check/second/verify7.py 2,1,1,1,1,1 599 700 0 --part 3 0 out2/c211111.txt
    python3 -I -B check/second/verify7.py 2,1,1,1,1,1 599 700 0 --part 3 1 out2/c211111.txt
    python3 -I -B check/second/verify7.py 2,1,1,1,1,1 599 700 0 --part 3 2 out2/c211111.txt
    gunzip -c check/second/cert/cert_N7_1111111_th599_700_w0of1.txt.gz > out2/c1111111.txt
    python3 -I -B check/second/verify7.py 1,1,1,1,1,1,1 599 700 0 --part 2 0 out2/c1111111.txt
    python3 -I -B check/second/verify7.py 1,1,1,1,1,1,1 599 700 0 --part 2 1 out2/c1111111.txt

expected: each line "... passed P ... verified_failures 0 coverage_problems 0" with the counts of
check/second/expected/out_verify_N5_N6.txt, out_verify_N7_small.txt, out_verify_N7_big.txt (total 2,529,587 for N = 7).
(out_verify_N5_N6.txt was written with an earlier output format of verify7.py: its lines lack the "part 0/1" field,
come in another order, and include one line for the structure (3,1,1) with 0 instances. All counts agree.)

C(4, 43/25) and its control (fractions; about 1 min each):

    python3 -I -B check/second/cdec.py 4 43 25 2000 > out2/out_cdec_4_43_25.txt
    python3 -I -B check/second/cdec.py 4 17 10 2000 > out2/out_cdec_4_17_10.txt
    cmp out2/out_cdec_4_43_25.txt check/second/expected/out_cdec_4_43_25.txt
    cmp out2/out_cdec_4_17_10.txt check/second/expected/out_cdec_4_17_10.txt

Control (the instance with seven rows of Remark 7.7; it must fail at 524/700 and pass at 525/700 and 599/700):

    out2/fp7 single 524 700 7 0 121 122 124 79 87 103 63 3 3 3 3 3 3 3
    out2/fp7 single 525 700 7 0 121 122 124 79 87 103 63 3 3 3 3 3 3 3
    out2/fp7 single 599 700 7 0 121 122 124 79 87 103 63 3 3 3 3 3 3 3

expected: the three blocks of check/second/expected/out_control_74object.txt for these values of theta (that file
also has "== theta" header lines and a fourth block, for 526/700, which these commands do not print).

## Pitfalls
- zsh does not word-split unquoted variables: write each command out as above.
- Use -I -B with Python (no `__pycache__` inside the folder; the import in check/frrand7.py works under -I through an
  explicit sys.path insert of its own folder).
- run_fp.sh deletes and rewrites its own progress file for each structure; re-running a command repeats that
  structure from the start (a single structure can also be resumed by hand: the binary's arguments are
  p q minw lo hi badfile progressfile sizes t, with lo = last UNIT index + 1).
- The "elapsed" field of the DONE lines depends on the machine; check/summarize.sh removes it before the diff.
