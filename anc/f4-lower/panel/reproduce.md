(Saved by the run's main session (the lead session of run 2026-11-30-2246), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-12-01T01:53:51Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# panel/reproduce.md — REPRODUCE skeptic, run 2026-11-30-2246

context: subagent started by the run's lead session (Agent tool), model Fable 5.2 (fable)

Scope: I saw only the claim folder (copied to my working folder; the original was not modified). All file names below are relative to claim/. My own programs (mychk.c, mychk.py, mycount.py, brute4.c, mys4.c, drive.py, agg.py, fuzz.py) are in my panel working folder, not in claim/. No web request was made. Time used: about 36 minutes (01:16Z to 01:52Z), 4 worker processes, nice 10, each under an alarm cap; no process left behind.

## 0. Checksums
`shasum -a 256 -c` on object/SHA256SUMS.txt (28 files), check/SHA256SUMS.txt (27 files) and SHA256SUMS.txt (7 entries): every line OK. object/orders_n800.txt sha256 = b8a8c4e946918744b9fa350bf8dcbc04c8139776ecad0ea9671368bdb659ab44, as stated.

## 1. Definitions (quoted)
- k-majority tournament, as quoted in PROOF.md Definition 0.1 from ABKKW Section 1: "The tournament T realized by the orders P_1, ..., P_{2k-1} is the tournament on V in which an ordered pair uv is a directed edge if and only if u lies above v in at least k of the orders." The ABKKW paper itself is not in the folder, so I could not compare that sentence with the paper. The same definition is in the two saved status pages, which I did read:
  - status/combinatorics.org_v18i1p166.html (Fidler, abstract): "A $k$-majority tournament is realized by $2k-1$ linear orders on the set of vertices, where a vertex $u$ dominates $v$ if $u$ precedes $v$ in at least $k$ of the orders."
  - status/arxiv.org_abs_2607.23148.html (Ai and Yi, abstract): "there are $2k-1$ linear orders of the vertex set, repetitions allowed, such that $u\to v$ exactly when $u$ precedes $v$ in at least $k$ of them. Let $F(k)$ be the maximum domination number of a $k$-majority tournament."
- S_m (PROOF.md 0.3): "T has S_m if every m-set U of vertices has some z not in U with z -> u for every u in U."
- Source and no-source (PROOF.md Section 1): "A source of s is a point a such that for every other point b, a is above b in at least 4 coordinates ... s is no-source if it has no source."
- Piece and admissibility: "A piece is r = (r_0,...,r_6) in {0,1,...,t}^7. Point j is covered by r in coordinate i iff rank_i(j) < r_i ... r is admissible for s iff every point j is covered in at least 4 coordinates."
- Tail certificate (Lemma 2.1): "G_i(h) = sum{lambda_k : r^k_i >= h} and U_i(h) = sum{u_j : rank_i(j) >= h-1}. If G_i(h) <= U_i(h) for all i in {0,...,6} and all h in {1,...,t} ..."
- Certificate line format: "`i_0 .. i_6 | size | den | u_0 .. u_{t-1} | r:w;r:w;...` where r is a string of 7 digits (a piece) and w a non-negative integer weight, lambda_k = w_k/den, and u_j are exact rationals (written n/d)."
- Conventions: rank 0 = smallest value; index i_i is the i_i-th element of itertools.permutations(range(t)), listing points from lowest to highest.
- Canonical form and orbit size (Section 1, Encoding): "the lexicographically least sorted tuple over all t! relabellings"; "n_img(I) * 7!/prod(mult!)".

## 2. Proof steps re-derived (PROOF.md)
I re-derived each step by hand and found no gap.
- **Lemma 0.4 (a)-(c):** correct. A source is unique because 7 is odd.
- **Lemma 1.1:** on K_s the chain v_{i,0} <= v_{i,1} <= ... gives p_{j,i} <= v_{i,r_i-1} for every covered (j,i); 4 covered coordinates per point puts x^r in X(p). Correct.
- **Lemma 1.2:** transport of K_s, X(p) and the no-source property under (g, rho). Correct.
- **Encoding:** the canonical form is an orbit invariant, and orbit size = n_img * 7!/prod(mult!). Correct. In my checker n_img = t!/#{g : sorted(g I) = I}, by orbit-stabiliser for the action on multisets.
- **Lemma 2.1:** sum_k lambda_k L_{r^k}(p) = sum_i sum_h d_{i,h-1} G_i(h); sum_j u_j (sum_i p_{j,i}) = sum_i sum_h d_{i,h-1} U_i(h); d >= 0, row sums 1, so some piece with positive weight has L <= sum u. Correct; no sign condition on u is needed.
- **Lemmas 3.1 and 3.2:** correct. Distinct canonical no-source tuples have disjoint orbits of no-source tuples; sizes summing to N_t exhaust them.
- **Lemma 4.1:** the rounding y = ceil(Nx)/N lies in Y, a_y exceeds x by more than 2 theta, and the perturbation k s d with d = (1,1,1,1,1,1,-6) removes all ties for all but finitely many s while staying within theta. Correct. Constants recomputed in Fractions: N = 701, theta = 1/981400, M = C(707,7) = 17004576084168816, min delta = 1/4907, s < 1/100129745814019656134400.
- **Lemma 5.1:** the four smallest coordinates of a sum to at most 4/7 <= c. Correct.
- **Lemma 5.2:** z_i > x_i >= u_{j,i} on at least 4 coordinates for every j. Correct.
- **Lemmas 6.1 and 6.2:** correct.
- **Lemma 6.3:** the three cases are exhaustive, and in each the beater is outside U. Case 2 needs S_m of T7 for m = |U_a| <= 4, which holds. Correct.
- **Section 7:** c = 99/100 satisfies 4/7 <= c < 1; the product has at least 5,600 vertices; monotonicity by appending an order and its reverse is correct.

## 3. My own checker (written before opening any file in check/)
Before writing it I had read CLAIM.md, PROOF.md, REPRODUCE.md, the first lines of the object/ data files and the file names in check/; no check/ file content.

mychk.c (C, exact integer arithmetic in __int128 with overflow traps, no floating point) checks, per certificate line:
- F: format — exactly 7 indices in [0, t!), size > 0, den > 0, exactly t rationals, pieces of exactly 7 digits in 0..t, non-negative integer weights;
- S: the type has no source;
- A: every piece is admissible;
- W: weights sum to den;
- T: all 7t tail inequalities, exactly;
- B: sum u <= 99/100;
- C: the tuple is sorted and is the least sorted relabelled image;
- Z: stated size = orbit size;
- I: strictly greater than the previous line;
- K: entries 1 and 2 equal the chunk key (m1, m2);
- X: arithmetic overflow, counted as a failure.

Validation of the checker:
- A second implementation of mine in Python Fractions (mychk.py) agrees on all of t = 3 (7 lines), t = 4 (11,800 lines) and five t = 5 chunks from all four certifiers: (1,84) 1,596 lines; (23,25) 7,608; (11,84) 22; (14,48) 102; (15,48) 4,252.
- Mutation fuzz (fuzz.py), 3,000 mutated t = 5 lines, per-line verdict of mychk against an independent Fractions evaluation: "agree 3000, disagree 0; verdicts pass 1259, fail 1741".
- Negative controls: changed den, changed weight, lowered u, wrong size, lowered piece digit, a type with a source, a duplicated line, an empty file, an unsorted tuple, a consistently relabelled non-canonical tuple (only C fires), a wrong chunk key, a bound above c, a trailing ';', 6 indices and an 8-digit piece are all rejected.
- I also read check/verify_k4.py afterwards; it tests the same hypotheses.

## 4. Counts N_t (my own)
mycount.py (DP over the counters "0 above b") and brute force:
- t=3 DP labelled no-source = 21000 of 279936; brute force over all 6^7 tuples: 21000.
- t=4 DP = 688128000 of 4586471424; brute4.c over all 24^7 tuples: "tuples=4586471424 no-source=688128000".
- t=5 DP = 77158029312000 of 358318080000000.

## 5. t = 3 and t = 4 (object/cert_t3.txt, object/cert_t4.txt), every line, my checker
- t=3: lines=7, sizesum=21000, badlines=0, maxbound=171429/200000, PASS.
- t=4: lines=11800, sizesum=688128000, badlines=0, maxbound=912133/1000000, PASS.
Size sums equal my N_3 and N_4, and every line is canonical, distinct, no-source and has the right orbit size. So C4.1 and C4.2 hold for t = 3, 4.

## 6. t = 5, exhaustive (all 949 non-empty chunks, every line)
For every non-empty ledger row I ran enum7 (chunk m1, m2) and the certifier named for that row, with the builds of REPRODUCE.md step 1:
- cert5w mode 2: 154 chunks;
- cert5w2 mode 4: 644 chunks;
- cert5r built -O3 -march=native: 143 chunks;
- cert5 built -O3 -march=native: the 8 untagged run5 rows.
I then took the sha256 of the stream and ran mychk on every line with the chunk key. The generators were used only as generators. Output of my aggregation (agg.py):

    chunks with a row: 949 (run6 798, run5 151); duplicate rows 0
    chunks failing any of [mychk exit 0, PASS, 0 bad lines, lines = ledger orbits = lines of R, size sum = ledger labelled]: 0 []
    sha256(regenerated stream) = recorded hash: run6 (ledger) 798 of 798; run5 (stream_sha column of results/r5regen) 151 of 151
    certifier per chunk: {'cert5w2:4:160': 644, 'cert5w:2:160': 154, 'cert5r_native': 143, 'cert5_native': 8}
    lines checked by mychk: 149502716 (run6 146381586 + run5 3121130); required 149502716: True
    sum of orbit sizes: 77158029312000; my DP N_5 = 77158029312000: True
    pieces checked: 2597893909; bytes of certificate streams: 53544088921
    largest certificate bound: 987017/1000000 (= 0.987017) <= 99/100: True
    generator seconds (enum7 + certifier, wall, summed): 6191; hash + mychk seconds: 284

Consequences, from my checker alone:
- **C4.2:** every one of the 149,502,716 lines satisfies the hypotheses of Lemma 2.1 with bound <= 99/100.
- **C4.1:** every line is canonical, no-source and has the correct size; lines are strictly increasing within a chunk; every line carries its chunk key and the 949 keys are distinct; sizes sum to N_5. By Lemma 3.2 the list is complete.
This does not depend on the enumerators being correct or on any hash.

Determinism: all 798 run6 streams reproduce the ledger sha256 byte for byte, and all 151 run5 streams reproduce the stream sha256 recorded in object/results/r5regen/.

## 7. S_4 of object/orders_n800.txt and P5 = P7 (my own code, mys4.c)
    n=800 voters=5 arcs=319600 (C(800,2)=319600) ordered pairs with [4-of-7 in P7] != [3-of-5 in P5]: 0 ; pairs with P7 count != P5 count + 1: 0
    sets without a common beater: 1-sets 0, 2-sets 0, 3-sets 0, 4-sets 0 of 16938959800 4-sets checked (C(800,4)=16938959800)
Each of the five lines is checked to be a permutation of 0..799; line i is read best first.

## 8. REPRODUCE.md steps run as written (in a work/ folder inside my copy)
- **Steps 0-3:** outputs as stated.
  - t2_counts.py and burnside.py: 149502716 no-source orbits, 77158029312000 labelled.
  - t1_constants.py and t7_ledger_check.py: as stated.
  - verify_k4.py --complete: PASS for t = 3 and t = 4.
  - brute.py 3 and 4: 7 / 11800 orbits, 21000 / 688128000 labelled.
- **Step 4:**
  - s4check: "4-sets checked=16938959800 without common beater=0" and 0 P5/P7 mismatches.
  - chk5: "S1 yes S2 yes S3 yes S4 yes".
  - t10_p5p7.py: PASS.
- **Step 5:** enum7 summary "orbits=149502716 labelled=77158029312000"; ENUM7_IDENTICAL and INDEP_IDENTICAL both printed (cmp against object/results/enum/).
- **Step 6:** all rows pass, sha True.
- **Step 7:** replaced by Section 6 above, as REPRODUCE.md note (b) allows. I did not repeat the authors' 12-CPU-hour Python pass.
- **Step 8:** final_check.py on object/ ends with PASS (failed conditions 0).

## 9. Defects found (none affects the claim)
1. **REPRODUCE.md step 6, expected output.** The awk command also selects run5 chunk (23,31), so the commands produce 15 rows, not the 13 listed. The two extra rows pass: canon "r5 23 31 3344 2022451200 True True 0 0 0 0 0 PASS" and run5verify "23 31 3344 True True 3344 PASS 95241/100000 PASS". The text says "two run5 chunks". This is a documentation mismatch only.
2. **Run5 ledger hashes.** The sha256 values in object/run5_done_all.tsv are of gzip files that are not in the folder, so they cannot be checked from the folder. This is disclosed in PROOF.md 3.3 and REPRODUCE.md note (a). I checked the regenerated streams against the stream_sha column of object/results/r5regen/ instead (151 of 151). The tables object/results/r5verify/ and the gz columns of r5regen/ are the authors' record only. The proof does not need them: my checker passed every regenerated line.
3. **PROOF.md 3.3 size figure.** It says "about 19 GB" for the t = 5 list; the regenerated certificate streams total 53,544,088,921 bytes. A descriptive figure, not used in the proof.
4. **Python version.** REPRODUCE.md mentions Python 3.9; python3 here is 3.14.2 and every step ran.

## 10. Verdict
Covered: every proof step; every certificate line for t = 3, 4, 5 with my own exact checker (149,514,523 lines in all); canonicity, orbit size, no-source and distinctness of every representative; the completeness totals against my own counts; byte-for-byte regeneration of all 949 streams; S_4 of the 800-candidate profile over all 4-sets; and the P5 = P7 identity. No mismatch in any claimed value, no missing object needed by the proof, no non-determinism.

pass: true
