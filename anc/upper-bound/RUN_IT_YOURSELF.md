# Run it yourself (fresh shell, from this folder; needs sh, a C compiler `cc` and shasum or sha256sum)

    sh verify-it-yourself/run_checks.sh

Expected output: the lines in verify-it-yourself/RECEIPTS.md, ending with

    negative control failed as required: prod 2 4 above
    checker wall time: 26 s
    all checks passed: object hash; Theorem B's proof executed on every (2,3), (2,4), (3,4)-ABMT with |V| <= 5 and the 2-product reduction for k = 2, 3 and n <= 5, 0 failures; 3 negative controls failed as required
    PASS

(the wall time varies with the machine).

Line endings: object/PROOF.md is UTF-8 text with LF line endings. A checkout that converts line endings (for
example git with core.autocrlf=true on Windows) changes its bytes, and then the sha256 check fails by design; check
the folder out with LF line endings.

What it checks:
1. object/PROOF.md is byte for byte the proof that was reviewed (sha256), and object/ holds exactly one file.
2. verify-it-yourself/abmt_check.c is compiled (cc -O2) into a temporary folder that is removed afterwards.
3. `abmt T M 5` for (T,M) = (2,3), (2,4), (3,4): for every ABMT with n = |V| = 1..5, L1 = identity, L2..LM every
   multiset of permutations and every split (A,B), the proof of Theorem B (object/PROOF.md section 2) is executed
   recursively and every step is asserted (see the header of abmt_check.c). The per-n lines give the number of
   ABMTs and how many fall in the base cases (an empty side), in Case I only, in Case II only, or in both (then both
   branches are executed). Each run must print its exact count lines with fails=0.
4. `prod K 5` for K = 2, 3: for every K-majority tournament with n = 1..5 vertices (L1 = identity, the other
   lists every multiset), the 2-product lists give exactly Fidler's 2-product, "C dominates V*" is equivalent to "C
   dominates T" for every subset C, and the proof's answer projects to a dominating set of size <= C(2K-1,K).
5. Negative controls, each must fail with an exact failure count: the scheme parameter a lowered by one at every
   level (`abmt 2 3 5 nega`), b lowered by one (`abmt 3 4 4 negb`), and the copy inserted above instead of below in
   the 2-product (`prod 2 4 above`).

To run one part by hand:

    cc -O2 -o abmt_check verify-it-yourself/abmt_check.c
    ./abmt_check abmt 2 4 5
    ./abmt_check prod 3 5

The object cannot be rebuilt by a program: it is a written proof. The claim's own test programs (an executor of
the proof in C, two programs for the reduction, the table arithmetic) are in how-we-built-it/ with their commands
(how-we-built-it/BUILD.md and how-we-built-it/REPRODUCE.md).
