# Archive additions for version 0.2: F(8) >= 7 and F(10) >= 8

Programs, expected outputs and full proof texts for Theorems 1.4 and 1.5 of the note "Dominating sets in majority
tournaments" (P. Moros, review draft of 2 December 2026, version 0.2). The two folders sit next to
`upper-bound/`, `f4-lower/` and `f3-net/` in this folder (`anc/`); the note refers to them as
`f8-lower/` and `f10-lower/`.

| Folder | Result | Sections of the note |
|---|---|---|
| `f8-lower/` | Some 15-voter 8-majority tournament has property S_6; F(8) >= 7, so F(k) >= 7 for every k >= 8 | 5, 6, 7.1, 7.2, 7.4 |
| `f10-lower/` | Some 19-voter 10-majority tournament has property S_7; F(10) >= 8, so F(k) >= 8 for every k >= 10 | 5, 6, 7.1, 7.3, 7.4 |

Each folder holds:

- `PROOF.md`: the full written proof in the form in which it was produced and reviewed (plain text, its own lemma
  numbers, a list of corrections and a concordance with the note at the end). The note is self-contained; `PROOF.md`
  is the longer original, and the note cites it only for the integer-size bounds of the C program (`f10-lower/PROOF.md`,
  Lemma 4.6).
- `RUN_IT_YOURSELF.md`: every command, with the expected result.
- `check/`: the programs; `check/expected/`: their outputs from the original runs; `check/second/`: a second program
  written separately, with its expected outputs.

`SHA256SUMS-v0.2` lists every file of the two folders (check with `shasum -a 256 -c SHA256SUMS-v0.2` from the folder `anc/`).

## What has to be computed

The proofs rest on five finite statements (Sections 6 and 7 of the note):

| Statement | Used for | Decided by | Output that shows it |
|---|---|---|---|
| C(4, 43/25) (Proposition 6.5): 10 cases x 2000 grid cells, all values positive | both theorems | `check/cfail.py` in either folder (the two copies differ only in the header comment) | `check/expected/out_cfail_4_43_25.txt` |
| FP*_6(5, 3/4) and FP*_6(6, 3/4) (Proposition 7.4) | F(8) >= 7 | `f8-lower/check/fpN.py`, `f8-lower/check/fp6tl_th.py` | `f8-lower/check/expected/key_*_th34.txt` (final lines), `f8-lower/check/expected/full/` (complete outputs) |
| FP*_7(5, 599/700), FP*_7(6, 599/700), FP*_7(7, 599/700) (Proposition 7.5) | F(10) >= 8 | `f10-lower/check/fpNx.c` (built by `build.sh`, run by `run_fp.sh`) | `f10-lower/check/expected/summary_k10.txt` (final lines and totals), `f10-lower/check/expected/full/` (complete outputs; `k10_bad.txt` is empty) |

Everything else in `check/` is a control (a run that must report failures, and does), a self-check, or evidence that
is not a step of the proof.

## Programs and commands

All commands are run from inside the folder named in the first column. `PY` is a Python 3 interpreter; where the last
column says "numpy, scipy" it must have these packages, otherwise the standard library is enough. Times are those
reported for the original runs (wall clock on a loaded shared machine) unless marked otherwise.

### f8-lower (F(8) >= 7)

| Program | What it decides | Command | Time, needs |
|---|---|---|---|
| `check/cfail.py` | C(4, 43/25) by the grid of Lemma 6.4 (ii), exact fractions | `PY -I -B check/cfail.py 4 43 25 2000` | 5 s |
| `check/cfail.py` (controls) | C(4, 17/10) and C(4, 27/16) fail on the grid (46 and 109 cells) | `PY -I -B check/cfail.py 4 17 10 2000`; `PY -I -B check/cfail.py 4 27 16 2000` | 5 s each |
| `check/fpN.py` | FP*_6(N, 3/4) for one block structure B (a partition written with commas): every canonical row set, every cap vector, for N = 5 every further cut set | `PY -I -B check/fpN.py N B 3/4 OUTFILE`, for the 7 partitions of 5 and the 10 partitions of 6 other than 1,1,1,1,1,1 | seconds to 8 min each ((2,1^4): 402-484 s); numpy, scipy |
| `check/fp6tl_th.py` | FP*_6(6, 3/4) for the block structure (1^6) | `PY -I -B check/fp6tl_th.py 0 1 OUTFILE 3/4` | 310-360 s; numpy, scipy |
| `check/run_all.sh` | runs all of the above and the controls and compares with `check/expected/` | `sh check/run_all.sh PY` | about 7 min, three processes; numpy, scipy |
| `check/fpN.py`, `check/fp6tl_th.py` (controls) | the same programs at theta = 59/100, 7/12 (N = 5) and 13/20 (one slice of (1^6)) report the failing instances O_5 and O_6 | see `RUN_IT_YOURSELF.md`, step 5 | seconds; numpy, scipy |
| `check/orbitcheck.py`, `check/orbitcheck_blocks.py` | self-check: canonical tuples = orbits found by brute force, small cases | see `RUN_IT_YOURSELF.md`, steps 7, 7b | 1 min; numpy for the first |
| `check/lowobj.py` | exact data for the instances O_4, O_5, O_6 (evidence) | `PY -I -B check/lowobj.py` | 1 s |
| `check/frrand_s.py` | exact values of the fractional bound on 1000 random (8,6) types (evidence for Lemma 5.5 (b)) | `PY -I -B check/frrand_s.py 8 1000 8` | 2 s |
| `check/second/fpenum.c`, `certify.py`, `verify.py`, driver `run_fp.sh` | second program: FP*_6(5, 3/4) and FP*_6(6, 3/4) again, by enumerating every labelled instance, an exact rational simplex and an independent verifier | `mkdir -p out/second && cp check/second/fpenum.c check/second/certify.py check/second/verify.py check/second/run_fp.sh out/second/ && (cd out/second && PY=python3 sh run_fp.sh 3 4 5 6)` | about 1 CPU-minute; C compiler |
| `check/second/cbridge.py` | second program for C(4, 43/25): exact minimisation of the quadratic pieces, no grid | `python3 -I -B check/second/cbridge.py 4 43 25 400` | seconds |
| `check/second/arith.py` | the arithmetic of the proof of Theorem 1.4 (V = 35/4 = k - 1 + delta, D(t+1) = 105 odd) | `python3 -I -B check/second/arith.py` | 1 s |

### f10-lower (F(10) >= 8)

| Program | What it decides | Command | Time, needs |
|---|---|---|---|
| `check/build.sh` | compiles `check/fpNx.c` for N = 5, 6, 7 into `check/bin/` | `./check/build.sh` | 5 s; clang |
| `check/arith10.py` | the arithmetic of the proof of Theorem 1.5 (V = 76/7, kappa = 15199/1400, beta = 15199/15200) | `PY -I -B check/arith10.py` | 1 s |
| `check/cfail.py` | C(4, 43/25), as above | `PY -I -B check/cfail.py 4 43 25 2000` | 5 s |
| `check/fpNx.c` through `check/run_fp.sh` | FP*_7(N, 599/700) for the listed block structures: every doubly lexical row set that survives the filter, every cap vector, every choice of further cut sets | `./check/run_fp.sh out 599 700 2 N k10 B1 B2 ...` (the five command lines are in `RUN_IT_YOURSELF.md`, step 4) | 2-6 min in all; (1^7) and (2,1^5) 70-120 s each |
| `check/summarize.sh` | collects the final lines and the totals | `./check/summarize.sh out k10 5 6 7` | 1 s |
| `check/run_fp.sh` (controls) | at theta = 499/700 and 524/700 (N = 7), 419/700 (N = 5), 466/700 (N = 6) the program reports 12, 1, 22 and 86 failures | see `RUN_IT_YOURSELF.md`, step 5 | 1.5-3 min each for N = 7 |
| `check/lowobj7.py` | exact threshold of each failing control instance | `PY -I -B check/lowobj7.py out/ctrl524_bad.txt` | 1 s |
| `check/frrand7.py` (with `frlib.py`) | exact values of the fractional bound on 1000 random and 100 Borda-balanced (10,7) types (evidence for Remark 5.6) | `PY -I -B check/frrand7.py 10 1000 100 7` | 2 s |
| `check/second/fp7.c` through `check/second/run_list.sh` | second program: FP*_7(N, 599/700) again, one instance per orbit under the full symmetry group, certificates reconstructed in exact integers | `cc -O2 -Wall -o out2/fp7 check/second/fp7.c`, then the five `run_list.sh` lines of `RUN_IT_YOURSELF.md`, step 8 | about 5 CPU-minutes in all |
| `check/second/verify7.py` | re-checks the second program's certificates in rational arithmetic | one command per certificate file, `RUN_IT_YOURSELF.md`, step 8 | seconds for the small files; 0.5-3 min and 0.3-0.7 GB for each part of the three large (gzipped) files in the re-run described below (tens of minutes in the original runs on a loaded machine) |
| `check/second/cdec.py` | second program for C(4, 43/25) (grid) | `python3 -I -B check/second/cdec.py 4 43 25 2000` | 1 min |
| `check/second/compare.py` | tabulates outputs of the second program (not needed for a re-run) | | |

## What was re-run for this version

On 1 December 2026 the following were re-run from these folders exactly as shipped (after the header comments of the
programs had been edited), on macOS (arm64, Apple clang 17.0.0, Python 3.13.2), and compared with the expected
outputs:

- `f10-lower`: every step of `RUN_IT_YOURSELF.md` except the checksum step. That is: build; `arith10.py`; `cfail.py`
  at 43/25, 17/10, 27/16; all 33 runs of `fpNx.c` at 599/700 (summary identical to the expected one, failure file
  empty, 0 unit mismatches of 33); the four controls with `lowobj7.py`; `frrand7.py`; and for the second program all
  33 runs of `fp7.c` (final lines identical), `verify7.py` on every certificate file (2,529,587 instances for N = 7,
  all passed), `cdec.py` at 43/25 and 17/10, and the three single-instance controls. CPU time: about 7 minutes for the
  first program with its controls, about 4 minutes for the second program, about 9 minutes for `verify7.py`; no
  single command above 3 minutes.
- `f8-lower`: steps 1, 2, 7 (without `orbitcheck.py`), 7b and 8 (the second program with its verifier, `cbridge.py`,
  `arith.py`), all identical to the expected outputs; about 1 CPU-minute for the second program.

Not re-run: the first programs of `f8-lower` (`fpN.py`, `fp6tl_th.py`, and the self-check `orbitcheck.py`), because no
Python with numpy and scipy was available. For these the expected outputs of the original runs are included
(`f8-lower/check/expected/`), with the run times stated above: 310-360 s for `fp6tl_th.py`, 402-484 s for `fpN.py`
on (2,1^4), 101-107 s on (2,2,1,1), at most 18 s for each other structure, about 7 minutes for `run_all.sh`.

## Origin and wording

The folders were produced by an automated research workflow using Claude (Anthropic), set up and directed by the
author; every result was re-derived by separate review passes and re-decided by a separately written second program.
`PROOF.md` keeps the labels of that workflow, **PROVED-HERE** (proved in the file) and **KNOWN** (cited from the
literature and also proved in the file). The programs are licensed under the MIT licence and the texts under
CC BY 4.0, as in the rest of the repository.
