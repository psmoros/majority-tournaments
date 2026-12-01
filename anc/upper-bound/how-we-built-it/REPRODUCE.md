# REPRODUCE (claim folder of run 2026-11-30-2246, repair folder 2026-12-01-0102). Fresh shell (bash or zsh), from claim/.

Requirements: a C compiler (clang or gcc) and any python3 >= 3.8 (standard library only). Times below were measured
on the authors' shared machine (load about 30-40); expect less on an idle one.

## 0. Integrity
    shasum -a 256 -c SHA256SUMS.txt                       # every line OK

## 1. Build
    cd check
    cc -O2 -o thmB_exec thmB_exec.c

## 2. Theorem B executed on every small ABMT (PREREG item 2; each run prints "TOTAL ... fails=0")
usage: ./thmB_exec t m nmax [ordered] [negA negB]   (n = |V| = 1..nmax; L1 = identity; L2..Lm all multisets of
permutations, or all ordered tuples if ordered = 1; every split of V into (A,B))
    ./thmB_exec 2 3 5            # 237,302 ABMTs, under 1 s
    ./thmB_exec 2 4 5            # 9,489,746 ABMTs, about 5-10 s
    ./thmB_exec 3 4 5            # 9,489,746 ABMTs, about 5-10 s
    ./thmB_exec 2 4 5 1          # all ordered tuples: 55,518,946 ABMTs, about 30-60 s
    ./thmB_exec 3 4 5 1          # 55,518,946 ABMTs, about 30-60 s
    # optional, m = 5 (about 3 CPU-minutes each): ./thmB_exec 2 5 5 ; ./thmB_exec 3 5 5 ; ./thmB_exec 4 5 5

## 3. Negative controls (must FAIL at the maximality step: "fails=" > 0)
    ./thmB_exec 2 4 5 0 1 0      # scheme parameter a lowered by one at every level
    ./thmB_exec 2 4 5 0 0 1      # scheme parameter b lowered by one at every level
    ./thmB_exec 3 4 5 0 1 0 ; ./thmB_exec 3 4 5 0 0 1 ; ./thmB_exec 2 3 5 0 1 0 ; ./thmB_exec 2 3 5 0 0 1

## 4. The corollary's reduction (2-product), every allowed set projected (each ends "DONE all assertions passed")
usage: python3 coro_check.py k nmin nmax [sample_count seed]   (sample_count 0 or absent = exhaustive)
    python3 -I coro_check.py 2 1 5               # k = 2, n <= 5, exhaustive: 7,585 tournaments, about 10 s
    python3 -I coro_check.py 3 1 4               # k = 3, n <= 4, exhaustive: 17,682 tournaments, about 15 s
    python3 -I coro_check.py 4 1 3               # k = 4, n <= 3, exhaustive, under 1 s
    python3 -I coro_check.py 3 5 5 3000 11       # k = 3, n = 5, 3,000 random tournaments, about 5 s
    # optional: python3 -I coro_check.py 4 4 4   (k = 4, n = 4 exhaustive, 475,020 tournaments, about 7 min)
    # optional, the seeded samples PROOF.md section 5 cites:
    #   python3 -I coro_check.py 3 5 5 40000 21    (k = 3, n = 5, 40,000 random, about 50 s)
    #   python3 -I coro_check.py 4 4 4 1000 12     (k = 4, n = 4, 1,000 random, about 1 s)

## 4b. The corollary's reduction, second program (written by a different session; each "EXH"/"RND" line shows
## fail1=0 fail2=0 fail3=0 notequivA=0 notequivB=0; each "NEG-SUMMARY" line ends in "control DETECTED")
usage: python3 coro_indep.py exhaust k nmax [--nmin N] [--part I P] | random ... | negctl ... (see its header)
    python3 -I coro_indep.py exhaust 2 6         # k = 2, n <= 6: 267,145 tournaments, about 10 s
    python3 -I coro_indep.py exhaust 3 4         # k = 3, n <= 4: 17,682 tournaments, under 1 s
    python3 -I coro_indep.py exhaust 4 4         # k = 4, n <= 4: 475,490 tournaments, about 11 s
    python3 -I coro_indep.py negctl 2 5 ; python3 -I coro_indep.py negctl 3 4 ; python3 -I coro_indep.py negctl 4 3   # negative controls, about 2 s
    # optional, k = 3, n = 5 exhaustive in 8 parts (about 36 s each): for I in 0..7:
    #   python3 -I coro_indep.py exhaust 3 5 --nmin 5 --part I 8

## 5. Table
    python3 -I binom_table.py                    # C(2k-1,k) vs the recomputed Fidler Table 1 (3, 12, 44, 160, 587, 2177)
