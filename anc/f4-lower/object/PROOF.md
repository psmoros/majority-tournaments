# PROOF: some seven-voter 4-majority tournament has property S_5; hence F(4) >= 6, and F(k) >= 6 for every k >= 4

Prepared in run 2026-11-30-2246 (lens proof-audit, re-derived line by line from the draft of run 2026-11-30-1805,
lens k4-claimdraft), assembled for this folder. File names are relative to this folder (the folder holding this
file). Programs named here are listed with their sha256 values in Section 3.6 and check/SHA256SUMS.txt.

Labels. **PROVED-HERE**: proved in full in this file. **KNOWN**: from the literature, with exact quotation.
**COMPUTED**: a finite exact statement decided by the named deterministic programs (Section 3). No step of the
deduction uses floating point or an LP solver; floating point was used only to *find* certificates.

Credit. The method is that of N. Alon, G. Brightwell, H. A. Kierstead, A. V. Kostochka and P. Winkler (ABKKW),
"Dominating sets in k-majority tournaments", J. Combin. Theory Ser. B 96 (2006) 374-387, proof of Theorem 3: a finite
point set of the simplex that beats every vector of coordinate sum 10/11 (the net), followed by an "augmentation" of
the net by clones carrying a tournament with a smaller S-property and a case split on how the chosen set meets the
clone classes. Sections 4-6 below run this argument in 7 coordinates with 4-of-7 majority and with the 800-candidate
five-voter profile (S_4) in place of ABKKW's QR_7 clones (S_2). Monotonicity of F is from J. Ai and X. Yi, "The
maximum domination number of k-majority tournaments", arXiv:2607.23148v2 (2026), Section 5. The S_4 profile is the
object of the run-1714 claim folder (runs/2026-11-30-1714/claim/, object/orders_n800.txt). The tail-certificate
form of Lemma 2.1 and the census programs are from run 2026-11-30-1805 (lenses k4-census and k4-speed).

**Theorem.** Assume Statement C4(99/100) of Section 3 (a finite statement, COMPUTED). Then there is a seven-voter
4-majority tournament with property S_5; it has no dominating set of size at most 5. Hence F(4) >= 6, and
F(k) >= 6 for every k >= 4.

Conventions (those of check/verify_k4.py). Coordinates (= voters) i = 0,...,6; the points of a configuration
are labelled 0,...,t-1; ranks are 0-based with **rank 0 = smallest value**; "above" means larger value. A 7-tuple of
integers (i_0,...,i_6) with 0 <= i_i < t! denotes the type whose coordinate i lists the points from lowest to highest
as the i_i-th element of itertools.permutations(range(t)) (lexicographic order).

---------------------------------------------------------------------------------------------------------------------

## 0. Definitions

**Definition 0.1** [KNOWN, definition]. ABKKW, Section 1: "Let P_1, ..., P_{2k-1} be linear orders on a finite set
V. The tournament T realized by the orders P_1, ..., P_{2k-1} is the tournament on V in which an ordered pair uv is a
directed edge if and only if u lies above v in at least k of the orders. We say that a tournament T is a k-majority
tournament if it is realized by some set of 2k-1 linear orders." (Same notion: D. Fidler, Electron. J. Combin. 18
(2011) #P166, abstract: "A k-majority tournament is realized by 2k-1 linear orders on the set of vertices, where a
vertex u dominates v if u precedes v in at least k of the orders.") For k = 4: seven linear orders >_0,...,>_6 on a
finite set W, and u -> v ("u beats v") iff |{i : u >_i v}| >= 4. For u != v the two counts sum to 7, so exactly one
of u -> v, v -> u holds.

**Definition 0.2** [KNOWN, definition]. ABKKW, Section 1: "for vertex sets X, Y of V we say that X dominates Y and
write X -> Y if for every y in Y \ X there exists x in X such that x -> y. ... A dominating set in T is a set X of V
such that X -> V." and "let F(k) be the supremum of the size of a minimum dominating set in a k-majority tournament
(where the supremum is taken over all k-majority tournaments, with no restriction on their size)." gamma(T) denotes
the least size of a dominating set of T. (F(k) is finite, ABKKW; for a lower bound only one tournament is needed.)

**Definition 0.3.** ABKKW, Section 1: "A tournament has no dominating set of size t if and only if it satisfies the
property S_t: every set U of t vertices is dominated by some vertex not in U." Here: T has *S_m* if every m-set U of
vertices has some z not in U with z -> u for every u in U. For a set P of vertices, a *source of P* is an a in P with
a -> b for every b in P \ {a}.

**Lemma 0.4** [PROVED-HERE]. Let T be a tournament on a finite nonempty set W.
(a) A set U is not dominating iff some z not in U beats every member of U.
(b) If |W| >= m >= 1 and T has S_m, then T has S_s for every 1 <= s <= m, |W| >= m+1, and gamma(T) >= m+1.
(c) Every 2-set of vertices has a source, and a set has at most one source.

*Proof.* (a) By Definition 0.2, U is not dominating iff some z in W \ U has no u in U with u -> z; for u != z
exactly one of u -> z, z -> u holds, so this says z -> u for every u in U. (b) Let U be an s-set, 1 <= s <= m;
extend it to an m-set U' (possible as |W| >= m); a vertex outside U' beating all of U' lies outside U and beats U.
Applying S_m to any m-set gives a vertex outside it, so |W| >= m+1. A set of size s with 1 <= s <= m is not
dominating by S_s and (a); the empty set is not dominating since W is nonempty. So gamma(T) >= m+1. (c) Of two
vertices one beats the other. Two sources a != b of P would give a -> b and b -> a. QED

---------------------------------------------------------------------------------------------------------------------

## 1. Configurations, order types, closures, pieces

Delta = {x in R^7 : x >= 0, x_0 + ... + x_6 = 1}. For p = (p_0,...,p_{t-1}) in (R^7)^t, p_{j,i} is coordinate i of
point j. Put

  X(p) = { x in R^7 : x >= 0 and, for every j, |{i : x_i >= p_{j,i}}| >= 4 }.

(The *beater cost* V(p) = inf{sum_i x_i : x in X(p)} is the LP-style quantity of the census; the deduction below
uses X(p) directly and needs no statement about V.)

**Order types.** A type of t points is s = (s_0,...,s_6), each s_i a linear order of {0,...,t-1} written from lowest
to highest: s_i(q) is the point of rank q in coordinate i, and rank_i(j) is the q with s_i(q) = j. For p in (R^7)^t
put v_{i,q}(p) = p_{s_i(q), i} (0 <= q <= t-1), v_{i,-1}(p) = 0 and d_{i,q}(p) = v_{i,q}(p) - v_{i,q-1}(p). The
*closure* of s is

  K_s = { p in (R^7)^t : d_{i,q}(p) >= 0 for all i and all 0 <= q <= t-1, and sum_i p_{j,i} = 1 for every j }.

Since v_{i,q} = d_{i,0} + ... + d_{i,q} >= 0 on K_s, K_s is contained in Delta^t: it is the set of t-tuples of points
of Delta whose coordinates obey the orders s with ties allowed. In s, point a is *above* point b in coordinate i iff
rank_i(a) > rank_i(b). A *source* of s is a point a such that **for every other point b**, a is above b in at least 4
coordinates (the count is taken separately for each b). s is *no-source* if it has no source. By Lemma 0.4(c) applied
to the tournament on the labels, a type has at most one source, and a no-source type has t >= 3.

**Pieces.** A piece is r = (r_0,...,r_6) in {0,1,...,t}^7. Point j is *covered by r in coordinate i* iff
rank_i(j) < r_i (r_i = 0 covers nothing; coverage depends on s only). r is *admissible* for s iff every point j is
covered in at least 4 coordinates. Its linear form is

  L_r(p) = sum over i with r_i >= 1 of v_{i, r_i - 1}(p) = sum_i sum_{h=1}^{t} [r_i >= h] d_{i,h-1}(p),

and its *vector* x^r(p) has x^r_i = v_{i,r_i-1}(p) if r_i >= 1 and x^r_i = 0 if r_i = 0, so sum_i x^r_i = L_r(p).

**Lemma 1.1 (pieces give beater vectors)** [PROVED-HERE]. For every type s, every admissible r and every p in K_s:
x^r(p) lies in X(p).

*Proof.* On K_s every v_{i,q} >= 0, so x^r >= 0. If j is covered in coordinate i then rank_i(j) <= r_i - 1, and the
non-decreasing chain v_{i,0} <= v_{i,1} <= ... (all d >= 0) gives p_{j,i} = v_{i,rank_i(j)} <= v_{i,r_i-1} = x^r_i.
Each j is covered in at least 4 coordinates, so |{i : x^r_i >= p_{j,i}}| >= 4 for every j. QED

(Converse, not needed: for p in K_s, min over admissible r of L_r(p) equals V(p); see draft Lemmas 1.1-1.2(ii) of
run 1805. It explains why the census bounds are two-sided where certificates are optimal; it is not used below.)

**Lemma 1.2 (symmetry)** [PROVED-HERE]. Let g be a permutation of the labels and rho a permutation of the
coordinates. For p in (R^7)^t let (Psi p)_{g(j), rho(i)} = p_{j,i}, and let s' be the type with s'_{rho(i)} = g o s_i
(the order s_i with every label j replaced by g(j)). Then:
(i) Psi(K_s) = K_{s'} (and Psi is a bijection with inverse of the same form);
(ii) x' lies in X(Psi p) iff the vector x with x_i = x'_{rho(i)} lies in X(p); the two have the same coordinate sum;
(iii) s' is no-source iff s is no-source.

*Proof.* In coordinate rho(i) of Psi p the point g(j) carries the value p_{j,i}; in s' the point of rank q in
coordinate rho(i) is g(s_i(q)), so v'_{rho(i),q}(Psi p) = p_{s_i(q),i} = v_{i,q}(p) and d'_{rho(i),q}(Psi p) =
d_{i,q}(p); row sums are permuted. This gives (i). For (ii): for each point g(j),
|{i' : x'_{i'} >= (Psi p)_{g(j),i'}}| = |{i : x'_{rho(i)} >= p_{j,i}}|. For (iii): rank'_{rho(i)}(g(a)) =
rank_i(a), so g(a) is above g(b) in coordinate rho(i) of s' iff a is above b in coordinate i of s; hence g(a) is a
source of s' iff a is a source of s. QED

**Encoding.** A type s of t points corresponds to exactly one 7-tuple of permutation indices (Conventions), so types
of t points = labelled 7-tuples, (t!)^7 of them. The group S_t x S_7 acts by (g, rho) as in Lemma 1.2: relabelling
maps index a to the index of (g(P[a][0]), ..., g(P[a][t-1])), and rho permutes the 7 entries. The *canonical form* of
a tuple is the lexicographically least *sorted* tuple over all t! relabellings (sorting is one rho); it is an orbit
invariant (the set of sorted relabelled images is the same for all members of an orbit), so a canonical tuple lies
in the orbit of every tuple it is the canonical form of, and distinct canonical tuples lie in distinct orbits. The
*orbit size* of a tuple I is n_img(I) * 7!/prod(mult!), where n_img(I) is the number of distinct sorted relabelled
images and mult runs over the multiplicities of the entries of I (relabelling is a bijection on indices, so all
images have the same multiplicities, and a sorted image with these multiplicities is the sorted form of exactly
7!/prod(mult!) tuples).

---------------------------------------------------------------------------------------------------------------------

## 2. Tail certificates

**Lemma 2.1 (tail certificate)** [PROVED-HERE]. Fix a type s of t points, pieces r^1,...,r^K that are all admissible
for s (repetitions allowed), weights lambda_k >= 0 with sum_k lambda_k = 1, and reals u_0,...,u_{t-1} (any sign).
For 1 <= h <= t put G_i(h) = sum{lambda_k : r^k_i >= h} and U_i(h) = sum{u_j : rank_i(j) >= h-1}. If
G_i(h) <= U_i(h) for all i in {0,...,6} and all h in {1,...,t}, then for every p in K_s some k with lambda_k > 0 has
L_{r^k}(p) <= sum_j u_j; consequently x^{r^k}(p) lies in X(p) and has coordinate sum <= sum_j u_j (Lemma 1.1).

*Proof.* Let p be in K_s and write d_{i,q} = d_{i,q}(p) >= 0. Since 0 <= r^k_i <= t,
  sum_k lambda_k L_{r^k}(p) = sum_i sum_{h=1}^{t} d_{i,h-1} sum_k lambda_k [r^k_i >= h] = sum_i sum_{h=1}^{t} d_{i,h-1} G_i(h).
Since p_{j,i} = v_{i,rank_i(j)} = sum_{h=1}^{t} [h-1 <= rank_i(j)] d_{i,h-1},
  sum_j u_j (sum_i p_{j,i}) = sum_i sum_{h=1}^{t} d_{i,h-1} U_i(h).
Termwise d_{i,h-1} G_i(h) <= d_{i,h-1} U_i(h) (as d >= 0), and sum_i p_{j,i} = 1 for every j, so
sum_k lambda_k L_{r^k}(p) <= sum_j u_j. The lambda_k with lambda_k > 0 sum to 1, so a weighted average of the
corresponding L_{r^k}(p) is <= sum_j u_j and some term with lambda_k > 0 is <= sum_j u_j. QED

(Pieces with lambda_k = 0 and repeated pieces are harmless. No sign condition on u is needed. Minimising sum_j u_j
over (lambda, u) is the LP dual of max over K_s of min_r L_r; the census used early-stopped, non-optimal certificates,
which are still valid by this lemma.)

**Certificate line format** (one line per orbit representative), as read by check/verify_k4.py:
`i_0 .. i_6 | size | den | u_0 .. u_{t-1} | r:w;r:w;...` where r is a string of 7 digits (a piece) and w a
non-negative integer weight, lambda_k = w_k/den, and u_j are exact rationals (written n/d). verify_k4.py (Python
standard library only: fractions, itertools, math; no LP solver, no floating point in any test) recomputes the ranks
from the indices and checks, per line: no source (for every a some b with a above b in fewer than 4 coordinates);
every piece has 7 digits in {0..t} and is admissible; weights are integers >= 0 summing to den (den = 0 aborts the
run); all 7t inequalities G_i(h) <= U_i(h), h = 1..t, in Fractions; sum_j u_j <= c. With --complete (used for t = 3,
4) it also checks canonicity, distinctness and stated orbit sizes, and recomputes the labelled no-source count by a
DP. These are exactly the hypotheses of Lemma 2.1 plus sum_j u_j <= c (audit of the code: Section 3.6).

---------------------------------------------------------------------------------------------------------------------

## 3. The finite census statement C4(99/100)

**Statement C4(c).** For each t in {3, 4, 5} there is a finite list L_t of 7-tuples of permutation indices (each
with a stated size and a certificate line) such that
 (C4.1) every no-source type of t points in 7 coordinates lies in the S_t x S_7 orbit of some member of L_t; and
 (C4.2) every member of L_t carries a certificate line satisfying all hypotheses of Lemma 2.1 with sum_j u_j <= c.

**Consequence H4(c).** For every t in {3,4,5}, every no-source type s of t points and every p in K_s, there is
x in X(p) with sum_i x_i <= c.

**Lemma 3.1 (C4 implies H4)** [PROVED-HERE]. C4(c) implies H4(c).

*Proof.* Let s be a no-source type of t points, p in K_s. By C4.1, s0 = (g, rho) s for some member s0 of L_t and
some (g, rho). By Lemma 1.2(i), Psi p lies in K_{s0}. By C4.2 and Lemma 2.1 there is x' in X(Psi p) with
sum x' <= c. By Lemma 1.2(ii), x with x_i = x'_{rho(i)} lies in X(p), and sum x = sum x' <= c. QED

**Lemma 3.2 (completeness criterion)** [PROVED-HERE]. Let N_t be the number of labelled no-source 7-tuples of t
points. Suppose every member I of a list L_t (i) equals its own canonical form, (ii) is no-source, (iii) has stated
size equal to its orbit size, (iv) is distinct from every other member, and (v) the stated sizes sum to N_t. Then
C4.1 holds for L_t.

*Proof.* By (i) and (iv) the members are distinct canonical forms, so their orbits are pairwise disjoint. By (ii)
and Lemma 1.2(iii) each orbit consists of no-source tuples. By (iii) and (v) the union of these orbits has exactly
N_t elements, so it is the whole set of no-source tuples. QED

### 3.1 The counts N_t [COMPUTED, by separately written programs]

N_3 = 21,000; N_4 = 688,128,000; N_5 = 77,158,029,312,000 (of (t!)^7 = 279,936; 4,586,471,424;
358,318,080,000,000). Method: #(with source) = t * #(label 0 is a source), valid because a source is unique
(Lemma 0.4(c)), and #(label 0 is a source) is a DP over the 7 coordinates on the counters "0 is above b". Programs (in
check/): verify_k4.py --complete (its DP; t = 3, 4), t2_counts.py (it also computes, enumeration-free by Burnside's
lemma, the orbit counts all = 132 / 84,825 / 703,593,825 and **no-source = 7 / 11,800 / 149,502,716** for
t = 3 / 4 / 5, matching the enumerators; under a second for t = 5), enum_indep/burnside.py (written separately, same
values), and final_check.py (its own DP, t = 3, 4, 5); run 1805's constants.py gave the same values.

### 3.2 t = 3 and t = 4 [COMPUTED, complete]

object/cert_t3.txt (7 lines) and cert_t4.txt (11,800 lines). `verify_k4.py 3 99/100 cert_t3.txt --complete`
and `verify_k4.py 4 99/100 cert_t4.txt --complete` print PASS: every line satisfies Lemma 2.1 with bound <= 99/100
(C4.2), and (i)-(v) of Lemma 3.2 are checked on the same lines (C4.1). Maximum certificate bounds:
171429/200000 = 0.857145 (t = 3; the exact maximum of V over the 7 closures is 6/7 = 0.857142..., run 1805) and
912133/10^6 (t = 4; exact maximum 301/330, run 1805).

### 3.3 t = 5: the list, and the chain of programs [COMPUTED]

The list L_5 is stored chunk by chunk, not in full (about 19 GB): chunk (m1, m2) = the representatives whose 2nd and
3rd entries are m1, m2. The ledgers object/run5_done_all.tsv (run 1805, lens k4-census; certifier cert5r) and
object/run6/done_w*.tsv (run 1805, lens k4-speed; certifier cert5w mode 2 on rows without a certifier column, 154
chunks, and cert5w2 mode 4 on rows naming "cert5w2:4:160", 644 chunks) record per chunk: orbit count, labelled count,
and the sha256 of the certificate stream (run6) or of the gzip file of the certificate stream (run5). Non-empty
chunks: 151 (run5, m1 in {14,16,17,21,23}) + 798 (run6, m1 in {0,1,2,3,5,6,7,8,9,10,11,15}) = 949, keys pairwise
distinct, orbit sum 149,502,716, labelled sum 77,158,029,312,000 = N_5 (check/t7_ledger_check.py,
check/final_check.py).

For every non-empty chunk the following steps were run from scratch with the binaries built from check/*.c (flags in
REPRODUCE.md); each step's table is in object/results/:
 (S1) R := output of `enum7 5 1 m1 m1+1 R 1 m2 m2+1` (the chunk's representatives with sizes; enum7 is deterministic:
      no randomness, no clock in its code).
 (S2) check/canon_all.py on R: every line is sorted and equals its canonical form (Lemma 3.2(i)), is no-source (ii),
      has the correct stated size (iii), has key (m1, m2), and lines are strictly increasing (iv within a chunk;
      distinct keys give iv across chunks); line count and size sum equal the ledger's orbit and labelled counts.
      Table: object/results/canon/canon_w*.tsv (columns: src m1 m2 lines size_sum lines_eq_ledger sizes_eq_ledger
      bad_canon bad_size bad_source bad_key nonincr verdict time).
 (S3) run6: C := output of the certifier named in the ledger row on R, and sha256(C) must equal the ledger hash.
      run5: the ledger hash is the sha256 of the GZIPPED file c_m1_m2.txt.gz written in run 1805 by `gzip -f`, whose
      header stores a file name and an mtime, so regeneration cannot reproduce it. check/run5regen.py therefore
      checked, per run5 chunk: sha256 of the stored .gz file (run 1805, not in this folder, 385 MB) = ledger hash;
      the sha256 S of its decompressed stream; and a fresh regeneration C := `cert5r_native R 990000 36 20 C`
      (cert5r built as in run 1805, `clang -O3 -march=native`) with sha256(C) = S. Table:
      object/results/r5regen/run5regen_w*.tsv (columns: m1 m2 orbits gz_sha_match stream_sha regen_match join_ok
      lines verdict time); the column stream_sha records S for every run5 chunk.
 (S4) join: C has as many lines as R and line n of C begins with the 7 indices and the size of line n of R (so the
      certified tuples ARE the canonicity-checked tuples). run6: check/joinall.py, which regenerates R and C, requires
      sha256(C) = ledger hash and the join, and records sha256(R); table object/results/join/join_w*.tsv (columns:
      m1 m2 orbits lines_R lines_C sha_C_match join_ok sha_R verdict time). run5: the join_ok column of
      run5regen_w*.tsv.
 (S5) verify_k4.py 5 99/100 C: PASS, with its printed lines= equal to the ledger's orbit count. run6:
      check/pyverify_all.py (regenerates C, requires nothing but records sha_match = [sha256(C) = ledger hash], runs
      verify_k4.py); table object/results/pyv/pyv_w*.tsv (columns: m1 m2 orbits sha_match verify_lines verdict
      max_bound time). run5: check/t13_run5_verify.py (sha256 of the stored .gz = ledger hash, then verify_k4.py on
      the decompressed stream); table object/results/r5verify/out_t13_run5_verify_w*.tsv (columns: m1 m2 orbits
      sha_match verify_lines verdict max_bound).
Why the pieces fit. run6: the file verified in S5 and the file joined in S4 have the same sha256 (the ledger's), so
they are the same bytes; S2 checked the R that S4 joined (enum7 is deterministic; joinall.py also records sha256(R)).
run5: S5 verified the stream of the .gz file whose sha256 is the ledger's; S3/S4 decompressed the same .gz file
(same sha256), found stream sha256 S, and found that the fresh regeneration has sha256 S and joins R. So in both
cases the lines verified by verify_k4.py are exactly the lines of R, line for line.
Then: (S2) over all chunks + the totals give (i)-(v) of Lemma 3.2 for L_5 = the union of the R's, i.e. C4.1; (S4)
identifies L_5 with the union of the verified C's; (S5) gives C4.2. Hence C4(99/100) for t = 5.

A reader who regenerates the certificates need not match any hash: for a chunk, ANY file C that joins R (S4) and
passes verify_k4.py with lines = orbits (S5) proves C4.2 for that chunk, by Lemma 2.1. The sha256 values only tie the
reader's files to the run-1805 record. check/run5verify.py is the reader's loop for run5 without the stored files
(regenerate R and C, join, verify_k4.py; it records whether sha256(C) = S); check/final_check.py accepts its table
object/results/run5verify/ in place of r5verify + r5regen.

Why S4 is needed (audit finding G8 of run 2026-11-30-2246): canon_all.py checks the enumerator's output R,
verify_k4.py checks the certifier's output C, and verify_k4.py in its t = 5 mode ignores the size column and does not
detect a duplicated or substituted line. The certifier sources do copy each input index tuple and size verbatim and
in order, emitting a line only for resolved inputs, and the ledgers record unresolved = 0; S4 replaces this reading
of the code by a mechanical check.

A PASS in a verdict column alone does NOT mean the chunk was verified: verify_k4.py prints PASS on an empty file
(lines=0) and on a file with a duplicated line. A chunk counts only if, in its row, sha_match is True, the verdict is
PASS and verify_lines equals the ledger orbit count (all three). check/final_check.py enforces exactly this for every
chunk, together with the canon, join and regeneration conditions and the totals.

### 3.4 What a reader must re-run, and the cost

REPRODUCE.md gives the commands with measured times. In short:
 1. Builds (seconds) with the flags of REPRODUCE.md step 1 (as in runs 1805/2246: enum7 -O2 -ffp-contract=off;
    cert5w, cert5w2, cert5r -O3 -ffp-contract=off; cert5r_native -O3 -march=native for the run5 streams).
 2. Counts (seconds): check/t2_counts.py, check/enum_indep/burnside.py, verify_k4.py's DP, check/final_check.py's DP.
 3. t = 3, 4 (seconds): verify_k4.py --complete on object/cert_t3.txt, object/cert_t4.txt.
 4. The two enumerators and their per-chunk comparison (a few CPU-minutes).
 5. t = 5, every chunk, S1-S5: enum7 (about 3 CPU-minutes for the whole t = 5 list), canonicity (about 0.07
    ms/line, about 3 CPU-hours), certifier regeneration (the ledgers' cert seconds: run6 3,763 s, run5 1,856 s; about 5,600
    CPU-seconds in all), join (negligible), verify_k4.py (about 0.3 ms/line, about 12 CPU-hours). Total about 16
    CPU-hours; parallel in chunks. A reader may replace the stdlib verification of step 5 by its own exact checker
    of the Lemma 2.1 inequalities (for example in C with exact integer arithmetic) on the regenerated C files; a
    random subset of chunks with sha256 comparison is a spot check, not the proof of C4.
 6. The S_4 check of object/orders_n800.txt (check/s4check.c, check/chk5.c; under a minute each) and the P5/P7
    equality (check/s4check.c and check/t10_p5p7.py: 319,600 pairs, 0 mismatches).
 7. check/final_check.py over object/results/ (seconds).

### 3.5 Status (lines of the check/final_check.py output of 2026-12-01T01:00:24Z; the Theorem needs all of it)

The Theorem needs all of the following; final_check.py checks all of them and ends with PASS or FAIL.
 - S5 over run6 (798 chunks; pyv rows: sha_match True, PASS, verify_lines = orbits, max_bound <= 99/100):
   final_check.py: run6 pyv (pyverify_all.py): rows 798; chunks required 798; with a passing row 798; failing 0; missing 0; rows outside the ledgers 0; malformed 0
 - S5 over run5 (151 chunks; r5verify rows: sha_match True, PASS, verify_lines = orbits): 151/151 chunks,
   3,121,130 lines, max bound 987017/10^6 (object/results/r5verify/).
   final_check.py: run5 r5verify (t13_run5_verify.py): rows 151; chunks required 151; with a passing row 151; failing 0; missing 0; rows outside the ledgers 0; malformed 0
 - Verified lines in all and the largest certificate bound:
   final_check.py: verified certificate lines 149,502,716 (run6 146,381,586 + run5 3,121,130); required 149,502,716; largest bound 987017/1000000 (= 0.987017)
 - S3/S4 over run6 (join rows: sha_C_match True, join True, lines_R = lines_C = orbits):
   final_check.py: run6 join (joinall.py): rows 798; chunks required 798; with a passing row 798; failing 0; missing 0; rows outside the ledgers 0; malformed 0
 - S3/S4 over run5 (r5regen rows: gz sha True, regeneration = stored stream, join True, lines = orbits):
   final_check.py: run5 regen+join (run5regen.py): rows 151; chunks required 151; with a passing row 151; failing 0; missing 0; rows outside the ledgers 0; malformed 0
 - S2 over all 949 chunks (canon rows: PASS, 0 defects, lines = orbits, size sum = labelled):
   final_check.py: canon (canon_all.py): rows 949; chunks required 949; with a passing row 949; failing 0; missing 0; rows outside the ledgers 0; malformed 0
   final_check.py: canon lines 149,502,716 (required 149,502,716); canon size sum 77,158,029,312,000 (required = DP 77,158,029,312,000)
 - Two enumerators (PREREG item 3): enum7 and check/enum_indep/enum.c agree on all 949 chunks (orbits, labelled sum,
   hashsum) and with the ledgers; totals 149,502,716 orbits, 77,158,029,312,000 labelled; Burnside (no
   enumeration) gives 149,502,716 no-source orbits (Section 3.1).
   final_check.py: chunks where enum7 != enum-indep (orbits, labelled, hashsum): 0
   final_check.py: chunks where enum7 != ledgers (orbits, labelled): 0
 - final_check.py (2026-12-01T01:00:24Z): [summary] chunks 949 = run5 151 + run6 798; fully passing: run6 798, run5 151; failed conditions 0
   final_check.py last line: PASS

### 3.6 Program versions (sha256)

check/SHA256SUMS.txt lists the sha256 of every program in check/. The audited versions (audit of run 2026-11-30-2246,
lens proof-audit) are: verify_k4.py 0c1d1dbdb1a3c9112c0be1dd7861d4c6d92e0c02d9de05356b9192b239d99c3a; canon_all.py
ccfb9a6287ce2415629165993a201d5b5dc4bfccbd8c4f1f38a3113913d4ef52; pyverify_all.py
73a52c5599d3b648969439bbb78f26915e341d097ed693577f3bc4d1f02f9471; enum7.c
bba27c0f1b54dfdf45b507f15e0b823281e262f1d7b1d0d7c5d19d2e0bdf7e7d; cert5w2.c
076a37945892fad09056ccca857a4d31c9a9c0852d02c412a57c677a452e7e2f. The other census programs: cert5w.c
fa51f746b61edc74aa7e05637f00cb7eb19eac26cc224b2fecac561d34da338b; cert5r.c
5ab63cbfcb50cfb3b3aed44d24d11705c66c31b6f3234e8e414fcb59e5fff187; joinall.py
0dbb2d3e043a5361e9992ea639fb61fc2e0e4bf6de3dc60d683f0d7c9b921a4d; run5regen.py
5533a000ca2c1720ac51f448a42a69d2f86c44b7f5461c503d894426b50aa091 (this version picks cert5 for the 8 untagged run5
rows m1 = 23, m2 = 24..31 and cert5r for the 143 rows tagged cert5r); cert5.c
4887bf0d3339460813b571998c1c7bcc6b517b1d8ddd967bfbdb573b4907fc00 (the run-1805 full-LP certifier that made those 8 rows).
Audit of verify_k4.py against Lemma 2.1 (line by line): ranks rk[j][i] = position of j in P[i_i] (rank 0 = lowest,
matches Section 1); source test = "for every b != a, count(rk[a][i] > rk[b][i]) >= 4" (matches); coverage
rk[j][i] < r[i] (matches r_i > rank); h in range(1, t+1) (matches 1..t); G = Fraction(sum of w with r[i] >= h, den),
U = sum of u_j with rk[j][i] >= h-1 (matches the tails); Fractions throughout; bound sum(u) <= c. Lenient points, all
harmless once S2+S4 hold: it does not check that the index tuple has exactly 7 entries (a 6-entry tuple is read as a
type with an all-tied coordinate) or that indices are >= 0 (Python wraps negative indices); it ignores the size
column and extra '|' fields in t = 5 mode; it does not detect duplicated lines; it prints PASS on an empty file.
After S4, every verified line carries exactly the 7 indices of a line of R, and S2 checked those to be a sorted,
canonical (hence in-range) 7-tuple; the line counts are checked against the ledger. Malformed numbers, short pieces,
trailing ';', missing fields or den = 0 abort the run (no verdict, counted as FAIL).

---------------------------------------------------------------------------------------------------------------------

## 4. Generic c-nets in 7 coordinates

**Definition.** For 0 <= c < 1, a *c-net* is a finite A contained in Delta such that every x in R^7 with x >= 0 and
sum_i x_i <= c has some a in A with a_i > x_i for all i. A is *generic* if no two distinct points of A share a value in
any coordinate. (ABKKW, proof of Theorem 3: "take a finite subset A of this simplex, with the property that, for any
vector (x_1, ..., x_5) with x_i >= 0 for each i and sum x_i = 10/11, there is some element a of A such that a_i > x_i
for each i. ... we can assume that there are no ties in these co-ordinate orders among elements of A." [KNOWN, for 5
coordinates; existence is proved in full below.])

**Lemma 4.1** [PROVED-HERE]. For every c with 0 <= c < 1 there is a generic c-net A; all coordinates of its points are
positive, and if c >= 1/2 then |A| >= 7.

*Proof.* Choose an integer N with 7/N < 1 - c and put theta = (1 - c - 7/N)/14 > 0. Let
Y = {y in (1/N)Z^7 : y >= 0, sum_i y_i < c + 7/N} (finite) and list its elements as y^1,...,y^M (M = |Y|). For
y in Y put delta_y = (1 - sum_i y_i)/7 > (1 - c - 7/N)/7 = 2 theta and a_y = y + delta_y (1,...,1); then
sum_i (a_y)_i = 1 and every coordinate of a_y is >= delta_y > 2 theta. Write a^k = a_{y^k}. (Different y may give
the same a_y, e.g. y = 0 and y = (1/N)(1,...,1); the list a^1,...,a^M may repeat points. This does not matter.)
*Net with margin.* Let x >= 0 with sum x <= c and y_i = ceil(N x_i)/N. Then x_i <= y_i < x_i + 1/N, so y >= 0 and
sum y < c + 7/N, i.e. y is in Y, and (a_y)_i = y_i + delta_y > x_i + 2 theta for all i.
*Perturbation.* Let d = (1,1,1,1,1,1,-6) (sum 0, every d_i != 0, max |d_i| = 6) and a^k(s) = a^k + k s d. For fixed i
and k != l, a^k_i + k s d_i = a^l_i + l s d_i holds for exactly one real s (the slopes k d_i, l d_i differ), so the
set of "bad" s is finite. Choose s in (0, theta/(6M)) outside it. Then sum_i a^k(s)_i = 1; |k s d_i| <= 6 M s <
theta, so every coordinate of a^k(s) exceeds 2 theta - theta > 0, and A = {a^1(s),...,a^M(s)} is contained in Delta;
for k != l the points a^k(s), a^l(s) differ in every coordinate (so they are M distinct points and A is generic);
and for x as above, with y^k = ceil(Nx)/N, a^k(s)_i > x_i + 2 theta - theta > x_i for all i. So A is a generic c-net.
*Size.* If c >= 1/2: for each i, x = c e_i gives a point of A with a_i > c >= 1/2, hence a_{i'} < 1/2 for all
i' != i; these seven points (i = 0..6) are pairwise distinct. QED

*Constants for c = 99/100* [COMPUTED exactly in Fractions, check/t1_constants.py]: the least N is 701
(7/700 = 1/100 is not < 1/100); theta = 1/981400; Y = {z/701 : z in Z^7, z >= 0, sum z <= 700}, M = C(707,7) =
17,004,576,084,168,816; min delta_y = 1/4907 > 2 theta = 1/490700; s < theta/(6M) =
1/100,129,745,814,019,656,134,400 (about 9.987e-24). The Theorem needs only existence, not this explicit net.

---------------------------------------------------------------------------------------------------------------------

## 5. The net lemmas for k = 4

For a generic A contained in Delta, voter i ranks A by coordinate i, larger value = above; T_A is the resulting
seven-voter 4-majority tournament (the orders are linear because A is generic): a -> b iff a_i > b_i for at least 4
coordinates i.

**Lemma 5.1** [PROVED-HERE]. Let A be a generic c-net with 4/7 <= c < 1. Then every a in A is beaten in T_A by some
z in A.

*Proof.* Let I be a set of 4 coordinates on which a takes its 4 smallest values (ties inside a broken arbitrarily)
and alpha the mean of a over I. Each of the other 3 coordinates of a is >= max_{i in I} a_i >= alpha, so
1 = sum_i a_i >= 4 alpha + 3 alpha, i.e. sum_{i in I} a_i = 4 alpha <= 4/7 <= c. Put x_i = a_i for i in I and
x_i = 0 otherwise: x >= 0 and sum x <= c. The net gives z in A with z_i > x_i for all i; for i in I this is
z_i > a_i, so z is above a for at least 4 voters: z -> a (in particular z != a). QED

**Lemma 5.2** [PROVED-HERE, given H4(c)]. Assume H4(c) and let A be a generic c-net. Let P be a subset of A with
3 <= |P| <= 5 that has no source in T_A. Then some z in A \ P beats every member of P.

*Proof.* Write P = {u_0,...,u_{t-1}}, t = |P|, and p = (u_0,...,u_{t-1}). Let s be the type whose s_i lists the
labels by increasing value of coordinate i (strict, as A is generic). Every u_j is in Delta and the chains of p are
strictly increasing, so p is in K_s. u_a is above u_b for voter i iff u_{a,i} > u_{b,i} iff rank_i(a) > rank_i(b);
hence a source of s would give a source of P in T_A, and s is no-source. By H4(c) there is x in X(p) with
sum x <= c; x >= 0. The net gives z in A with z_i > x_i for all i. For each j, I_j = {i : x_i >= u_{j,i}} has at
least 4 elements and z_i > x_i >= u_{j,i} on I_j, so z -> u_j, in particular z != u_j. So z is in A \ P and beats
every member of P. QED

---------------------------------------------------------------------------------------------------------------------

## 6. The product (ABKKW's augmentation, with an S_4 profile as the clone tournament)

**Profiles.** P5 = the five orders of object/orders_n800.txt (copied from runs/2026-11-30-1714/claim/object/;
sha256 b8a8c4e946918744b9fa350bf8dcbc04c8139776ecad0ea9671368bdb659ab44): 800 candidates W = {0,...,799}; line i is
voter i's order **best first**, and w is *above* w' in order i iff w appears earlier in line i. T5 is the 3-of-5
majority tournament: w -> w' iff w is above w' in at least 3 of the 5 orders (run-1714 CLAIM.md: "a beats b iff a
precedes b in at least 3 of the 5 orders"). [COMPUTED, run-1714 claim folder, re-checked in this claim folder by its
C checker: T5 has S_4, 0 failing 4-sets over all C(800,4).] Let sigma = (0, 1, ..., 799) best first and P7 = P5
followed by sigma and its reverse.

**Lemma 6.1 (an order and its reverse)** [KNOWN: Ai and Yi, arXiv:2607.23148v2, Section 5, proof of Theorem 1.1:
"observe that we can increase the number of orders by two without changing any margin by appending an order and its
reverse, so F is nondecreasing."; PROVED-HERE in one line]. The 4-of-7 majority tournament T7 of P7 equals T5. In
particular T7 has S_4 and, by Lemma 0.4(b) (|W| = 800 >= 4), S_m for every 1 <= m <= 4.

*Proof.* For w != w' exactly one of sigma, reverse(sigma) puts w above w', so the number of voters of P7 with w above
w' is the number for P5 plus 1; this is >= 4 iff the P5 number is >= 3. QED
[Mechanical check, check/t10_p5p7.py: all 319,600 pairs agree, and the P7 count is the P5 count plus 1.]

**Lexicographic product.** For a generic A contained in Delta and the profile P7 on W, let A[P7] be the profile on
A x W in which voter i (i = 0..6) ranks (a,w) above (a',w') iff a_i > a'_i, or a = a' and w is above w' in order i of
P7. Each of these 7 relations is a linear order on A x W: for a != a' genericity gives a_i != a'_i, so exactly one
of the two pairs is ranked above the other by the first clause; for a = a' the second clause is the linear order i of
P7; transitivity is that of a lexicographic order.

**Lemma 6.2** [PROVED-HERE]. In the 4-majority tournament T of A[P7]: for a != a', (a,w) -> (a',w') iff a -> a' in
T_A (for all w, w' in W); and (a,w) -> (a,w') iff w -> w' in T7.

*Proof.* If a != a', every voter compares (a,w), (a',w') as it compares a, a' (genericity). If a = a', every voter
compares them as voter i of P7 compares w, w'. Count voters. QED

**Lemma 6.3 (case split)** [PROVED-HERE; ABKKW's case split in the proof of Theorem 3, generalised: "If all three
elements are in the same [a], then we can readily find one element in A that dominates a, and then any of its clones
dominates U in [A]. Suppose two elements of U are clones of a, and the other is a clone of a different element b; if
a -> b, then by the property S_2 of [a] there is some other clone of a that dominates U, while if b -> a then some
clone of b dominates U. ... If, say, a dominates both b and c in A, then some clone of a dominates U."]. Let A be
generic and assume (a) every a in A is beaten by some vertex in T_A, and (b) every subset P of A with 3 <= |P| <= 5
and no source in T_A has a common beater in A \ P. Let T7 have S_4, |W| >= 4. Then the 4-majority tournament T of
A[P7] has S_5.

*Proof.* Let U be a 5-set of A x W and P = {a : (a,w) in U for some w}, so 1 <= |P| <= 5.
- *Case 1: |P| = 1, P = {a}.* By (a) some b in A beats a; b != a. For any w0 in W, z = (b,w0) is not in U (its first
  coordinate is not a) and beats every (a,w) in U (Lemma 6.2).
- *Case 2: |P| >= 2 and P has a source a in T_A.* Let U_a = {w : (a,w) in U}; 1 <= |U_a| <= 4 (a is in P, and some
  member of U lies outside the block of a since |P| >= 2). T7 has S_{|U_a|} (Lemma 6.1), so some w* in W \ U_a
  beats every w in U_a. Then z = (a,w*) is not in U (w* is not in U_a); it beats each (a,w) in U because w* -> w,
  and each (b,w) in U with b != a because a -> b (a is a source of P) (Lemma 6.2).
- *Case 3: |P| >= 2 and P has no source.* By Lemma 0.4(c), |P| >= 3, so 3 <= |P| <= 5 and (b) gives b in A \ P
  beating all of P. For any w0 in W, z = (b,w0) is not in U (b is not in P) and beats every member of U (Lemma 6.2).
The three cases are exhaustive (|P| = 1, or |P| >= 2 with or without a source). QED

---------------------------------------------------------------------------------------------------------------------

## 7. Proof of the Theorem

[PROVED-HERE, given C4(99/100).] Put c = 99/100; then 4/7 <= c < 1 and c >= 1/2. By Lemma 3.1, C4(c) gives H4(c).
Lemma 4.1 gives a generic c-net A (with |A| >= 7). Lemma 5.1 gives hypothesis (a) of Lemma 6.3, and Lemma 5.2 (with
H4(c)) gives hypothesis (b). Lemma 6.1 gives T7 = T5 with S_4 and |W| = 800. By Lemma 6.3 the 4-majority tournament
T realized by the seven linear orders A[P7] on the finite set A x W has S_5. It has |A| * 800 >= 5 vertices, so by
Lemma 0.4(b) (m = 5) gamma(T) >= 6, i.e. T has no dominating set of size at most 5. Hence F(4) >= 6. For k >= 4,
append k - 4 pairs (order, reverse order) to the seven orders of A[P7]: the result is 2k - 1 linear orders whose
k-majority tournament is T (Lemma 6.1 iterated: each pair adds 1 to both counts of every pair of vertices, and the
threshold rises by 1; KNOWN, Ai and Yi, Section 5), so F(k) >= 6. QED

## 8. Quantifier audit

(i) S_5 is checked on 5-sets only; smaller sets follow (Lemma 0.4(b)). (ii) Each constructed beater is shown to lie
outside U. (iii) The product has at least 6 vertices, so S_5 is not vacuous. (iv) Every no-source subset P of A with
3 <= |P| <= 5, in any labelling, realises a no-source type of t = |P| points; H4 covers every type of every orbit
(Lemma 3.1: orbit transport by Lemma 1.2, completeness by Lemma 3.2). (v) Sets with a source never use H4: Case 2
uses S_m of T7 with m <= 4, Case 1 uses Lemma 5.1. (vi) H4 is stated on the closures K_s, which contain the realised
(strictly ordered) configuration; types whose strict region is empty are covered as well, so no realisability
question arises. (vii) The net is generic (no ties between distinct points), which is what makes the voters' orders
on A and on A x W linear; ties inside one point's coordinates are irrelevant. (viii) The direction of "above" is the
same everywhere: larger coordinate value for A, earlier position (best first) for P5 and P7, rank 0 = smallest value
in the census; "beats" always means "above in at least 4 of the 7 orders" (at least 3 of 5 for T5).

## 9. Not claimed

F(4) >= 7; an explicit seven-voter profile (the tournament is a product of a generic net of about 1.7e16 points with
800 candidates); the true maximum of V (0.987017 is a certificate bound); anything about F(3); any statement for
k >= 5 beyond monotonicity.
