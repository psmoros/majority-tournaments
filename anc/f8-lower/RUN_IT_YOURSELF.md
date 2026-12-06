# RUN IT YOURSELF: the computations behind F(8) >= 7 (Theorem 1.4 of the note; Propositions 6.5 and 7.4)

Run every command from this folder (`f8-lower/`) in a fresh shell (bash or zsh). The first programs (steps 3-5 and
the self-check `orbitcheck.py`) need a Python 3 interpreter with numpy and scipy (the expected outputs were made with
CPython 3.13.2 and scipy's linprog with method 'highs'); below it is called PY. `check/cfail.py`, `check/lowobj.py`,
`check/frrand_s.py`, `check/orbitcheck_blocks.py` and everything in `check/second/` need only the standard library
(and a C compiler for the second program). All commands use isolated mode: PY -I -B. Outputs go to `out/`. Every
decision printed by the programs is made in exact integer or rational arithmetic; scipy only proposes the weights
that are then verified in fractions (Lemma 6.12 of the note). Times are wall-clock seconds per command from the
original runs on a shared machine (load average 10 to 40).

## Step 0. Integrity, from the folder one level up
    (cd .. && shasum -a 256 -c SHA256SUMS | grep -v ': OK$')      # expected: no output
    mkdir -p out

## Step 1. Arithmetic of the proof of Theorem 1.4 (V = 35/4, c_6(8) = 32/35, D(t+1) = 105 odd), standard library
    python3 -I -B check/second/arith.py > out/second_arith.txt
    cmp out/second_arith.txt check/second/expected/out_arith.txt && echo SAME
Key line: "k=8 D=15 c_6=32/35 D(t+1)=105 odd=True  (k-1+delta)/k*c_6 at delta=(2k+5)/12: 1  threshold (2k+5)/12=7/4".

## Step 2. Finite step (F1): C(4, 43/25) (Proposition 6.5; grid of 2000 cells) and its controls; standard library, ~5 s each
    PY -I -B check/cfail.py 4 43 25 2000 > out/out_cfail_4_43_25.txt
    PY -I -B check/cfail.py 4 17 10 2000 > out/out_cfail_4_17_10.txt     # control: must fail
    PY -I -B check/cfail.py 4 27 16 2000 > out/out_cfail_4_27_16.txt     # control: must fail
    for f in out_cfail_4_43_25 out_cfail_4_17_10 out_cfail_4_27_16; do cmp out/$f.txt check/expected/$f.txt && echo MATCH $f; done
Key lines: "t=4 tau=43/25 K=2000: cases 10 x intervals 2000; failures 0; min slack 143203/16000000 (0.008950) at
(2, [2], Fraction(1999, 2000))"; controls "failures 46" (tau = 17/10) and "failures 109" (tau = 27/16).

## Step 3. Finite step (F2): FP*(5, 3/4), all 7 block structures (a few seconds each)
    for B in 1,1,1,1,1 2,1,1,1 2,2,1 3,1,1 3,2 4,1 5; do
      PY -I -B check/fpN.py 5 $B 3/4 out/out_fpN_5_$(echo $B | tr , _)_th34.txt; done

## Step 4. Finite step (F3): FP*(6, 3/4), all 11 block structures
    PY -I -B check/fp6tl_th.py 0 1 out/out_fp6tl_th34.txt 3/4             # structure (1^6); 310 to 360 s
    PY -I -B check/fpN.py 6 2,1,1,1,1 3/4 out/out_fpN_6_2_1_1_1_1_th34.txt  # 402 to 484 s
    for B in 2,2,1,1 2,2,2 3,1,1,1 3,2,1 4,1,1 3,3 4,2 5,1 6; do
      PY -I -B check/fpN.py 6 $B 3/4 out/out_fpN_6_$(echo $B | tr , _)_th34.txt; done   # (2,2,1,1) 101 to 107 s, others <= 18 s
(The docstring and the default value in fp6tl_th.py describe theta = 11/12; the fourth argument 3/4 is the value of
the proof.)

## Step 5. Controls of (F2), (F3) (each must show failing instances: the instances O_5, O_6 of Remark 7.7)
    PY -I -B check/fpN.py 5 1,1,1,1,1 59/100 out/out_fpN_ctrl_5_1_1_1_1_1_th59_100.txt   # 6 BAD lines, x = 241/400
    PY -I -B check/fpN.py 5 1,1,1,1,1 7/12 out/out_fpN_ctrl_5_1_1_1_1_1_th7_12.txt       # 6 BAD lines, x = 29/48
    PY -I -B check/fp6tl_th.py 172 174 out/out_fp6tl_ctrl_th13_20.txt 13/20               # 1 UNVERIFIED line, O_6, x = 67/100
(Part 172 of 174 is the one prefix (31, 47, 55) of the (1^6) enumeration that starts the row set of O_6.)

## Step 6. Key lines of steps 3-5 and byte comparison with check/expected/
    for f in out/out_fp*.txt; do
      k=out/key_$(basename "$f" .txt | sed 's/^out_//').txt
      { grep '^DONE' "$f" | sed -E 's/ least margin.*$//'; echo "BAD_or_UNVERIFIED_lines $(grep -cE '^(BAD|UNVERIFIED)' "$f")"; } > "$k"
    done
    for e in check/expected/key_*.txt; do b=$(basename "$e"); cmp -s "$e" "out/$b" && echo "MATCH $b" || echo "DIFFER $b"; done
Expected: MATCH for all 21 key files. Each key file holds the DONE line without the floating-point margin and the
elapsed time, and the number of BAD or UNVERIFIED lines (0 in steps 3-4; 6, 6 and 1 in step 5). Key DONE lines:
- (1^6): "DONE part 0/1 stats {'prefix3': 174, 'mine': 174, 'M6': 37333, 'pairs': 5035869, 'valid': 4478, 'passed': 4478, 'unverified': 0}"
- (2,1^4): "DONE N=6 blocks [2, 1, 1, 1, 1] theta 3/4 stats {'rows': 41, 'group': 24, 'MT': 119679, 'pairs': 6875271, 'valid': 2387, 'checks': 2387, 'passed': 2387, 'bad': 0}"
- (1^5): "DONE N=5 blocks [1, 1, 1, 1, 1] theta 3/4 stats {'rows': 26, 'group': 120, 'MT': 515, 'pairs': 12725, 'valid': 71, 'checks': 1468, 'passed': 1468, 'bad': 0}"
- the other structures: check/expected/key_*.txt (the numbers of Table 1 of the note).
Fields: 'MT' (or 'M6') = canonical tuples of N independent rows ("row sets" in Table 1); 'pairs' = (row set, cap
vector) pairs; 'valid' = instances; 'checks' = memberships tested; 'passed' = memberships certified.

## Step 7. Evidence and self-checks (not proof steps)
    PY -I -B check/lowobj.py > out/out_lowobj.txt           # instances O_4, O_5, O_6 and a variant (standard library)
    PY -I -B check/orbitcheck.py > out/out_orbitcheck.txt   # canonical tuples = brute-force orbits at N = 4, 5 (imports numpy; all arithmetic exact)
    PY -I -B check/frrand_s.py 8 1000 8 > out/out_frrand_k8.txt   # exact FR on 1000 random (8,6) types (standard library)
    for f in out_lowobj out_orbitcheck out_frrand_k8; do cmp out/$f.txt check/expected/$f.txt && echo MATCH $f; done
Key lines: "N=5: brute-force orbits 515, orderly tuples 515, distinct 515, sets equal: True"; "k=8: 1000 random strict
types, certificate/bound failures 0, max FR 5744/6295 (0.912470) < c_6 = 32/35 (0.914286)".
(FR(s) is the value of the linear programme min{1.u : u >= 0, A u >= k 1}; by Lemma 5.5 (b) it is below c_6 = k/V.)

## Step 7b. Orbit self-check for the block-structure groups (evidence for Lemma 7.2; standard library; about 1 minute)
    PY -I -B check/orbitcheck_blocks.py 5 2,1,1,1 > out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 5 2,2,1 >> out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 5 3,1,1 >> out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 6 2,2,2 >> out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 6 3,1,1,1 >> out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 6 3,2,1 >> out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 6 4,1,1 >> out/out_orbitcheck_blocks.txt
    PY -I -B check/orbitcheck_blocks.py 6 2,2,1,1 >> out/out_orbitcheck_blocks.txt
    cmp out/out_orbitcheck_blocks.txt check/expected/extra/out_orbitcheck_blocks.txt && echo MATCH out_orbitcheck_blocks
Key lines: "sets equal: True" on all 8 lines; the orbit counts (1059, 287, 84, 3976, 15327, 6582, 382, 70142) equal the
'MT' counts of the corresponding fpN.py runs. (The structure (2,1^4), 41 rows, is not brute-forced: C(41,6) row sets.)

## All first-program steps at once
    sh check/run_all.sh PY > out_run_all_log.txt 2>&1; grep -c MATCH out_run_all_log.txt; grep -E 'DIFFER|Traceback|Error' out_run_all_log.txt
(runs steps 2-7, without step 7b, with at most three processes at a time and prints MATCH or DIFFER for every file in
check/expected/; expected: 27 MATCH lines, nothing from the second grep; about 7 minutes wall clock in the original
runs, no single command above 10 minutes.)

## Step 8. Second program (check/second/; written separately)
Needs a C compiler (cc) and any python3 (standard library only). It runs in a scratch copy under out/. About 2
minutes wall clock (about 1 CPU-minute).
    mkdir -p out/second && cp check/second/fpenum.c check/second/certify.py check/second/verify.py check/second/run_fp.sh out/second/
    (cd out/second && PY=python3 sh run_fp.sh 3 4 5 6 > ../second_fp_th3_4.txt 2>&1)
    cmp out/second_fp_th3_4.txt check/second/expected/out_fp_th3_4.txt && echo SAME          # expected: SAME
    grep -c '^certify .* not_in_conv 0 single_E' out/second_fp_th3_4.txt                     # expected: 18
    grep -c 'verified_not_in_conv 0 ' out/second_fp_th3_4.txt                                # expected: 18
    grep -c 'orbit_check OK' out/second_fp_th3_4.txt                                         # expected: 18
    python3 -I -B check/second/cbridge.py 4 43 25 400 > out/second_cbridge.txt
    python3 -I -B check/second/cbridge.py 4 27 16 400 >> out/second_cbridge.txt
    python3 -I -B check/second/cbridge.py 4 7 4 400 >> out/second_cbridge.txt
    python3 -I -B check/second/cbridge.py 5 15 8 400 >> out/second_cbridge.txt
    python3 -I -B check/second/cbridge.py 5 11 6 400 >> out/second_cbridge.txt
    python3 -I -B check/second/cbridge.py 5 9 5 400 >> out/second_cbridge.txt
    python3 -I -B check/second/cbridge.py 5 23 12 400 >> out/second_cbridge.txt
    cmp out/second_cbridge.txt check/second/expected/out_cbridge.txt && echo SAME             # expected: SAME
    grep -c 'RESULT C(4, 43/25) HOLDS' out/second_cbridge.txt                                 # expected: 1
    grep -c 'RESULT C(4, 27/16) FAILS (genuine)' out/second_cbridge.txt                       # expected: 1 (control)
(The lines of cbridge.py for t = 5 and of arith.py for k other than 8 are not used in the proof.)
