(Saved by the run's main session (the lead session of run 2026-11-30-2246), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-12-01T01:53:51Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# panel/reproduce.md — REPRODUCE skeptic (run 2026-11-30-2246, repair folder 2026-12-01-0102)

context: subagent started by the run's lead session (Agent tool), model Fable 5.2 (fable)

Scope: I saw only claim/ (copied to my panel working folder; all file names below are relative to claim/). My own programs (mycheck.c, mycoro.py, myrand.c) live in my working folder, not in claim/, and were written before I opened claim/check/. No web requests. Finished about 2026-12-01T01:41Z.

Instruction (verbatim from the kit): "Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."

## 1. Definitions quoted from papers/fidler2011.txt

- Definition 1: "A (t, m)-asymmetric bipartite majority tournament (ABMT), T = (V, E), consists of m ordered lists on a set V , an integer t, such that 1 ≤ t ≤ m, a disjoint ordered pair of sets (A, B) satisfying V = A ∪ B, and a set of edges E, such that for every u ∈ A, v ∈ B, (u, v) ∈ E if and only if u beats v in at least t lists, else (v, u) ∈ E."
- Definition 2: "Let T = (V, E) be a (t, m)-ABMT, given by lists L1 , . . . , Lm , let V = A∪B be a partition of V , and let 1 ≤ i ≤ m. The (a, b) domination scheme of (A, B) in Li , is a pair (δA , δB ), such that δA and δB are the greatest indices in Li which satisfy : 1. There exists a subset C of A satisfying |C| ≤ a, such that Li (x) ≥ δA for every x ∈ C, and such that C → y whenever y ∈ B satisfies Li (y) < δA . 2. There exists a subset D of B satisfying |D| ≤ b, such that Li (x) ≥ δB for every x ∈ D, and such that D → y whenever y ∈ A satisfies Li (y) < δB ."
- Lemma 1: "F(k) ≤ F̄(k)", with the proof text "A 2-product of a tournament T = (V, E) is a tournament T* which is composed of two disjoint copies of T , such that if v* is a copy of v and u ∈ V , u ≠ v, then (u, v*) ∈ E(T*) iff (u, v) ∈ E, else (v*, u) ∈ E(T*). In addition, ∀w ∈ V , (w, w*) ∈ E(T*). ... Clearly, k-majority tournaments are closed under the 2-product construction, by inserting a copy of each vertex directly under it in each list. If D is a solution to the bipartite domination problem in T*, where the partition consists of the two distinct copies of T , then the sources of the vertices of D in V constitute a dominating set of T ."
- Eq. (1): "F(k) ≤ F̄(k) ≤ F*(k, 2k − 1)."
- Also used: the note after Definition 1 ("a (t, m)-ABMT given by (A, B) and L1..Lm is identical to the (m − t + 1, m)-ABMT given by (B, A)"), Proposition 1, and the Section 1 definitions of k-majority tournament and dominating set.

The quotations in PROOF.md section 1 match the paper text.

## 2. Step-by-step re-derivation of PROOF.md

Theorem B: for 1 ≤ t ≤ m, every (t,m)-ABMT has C ⊆ A, |C| ≤ C(m,t), C → B, or D ⊆ B, |D| ≤ C(m,t−1), D → A.

| Step | What I checked | Holds |
|---|---|---|
| Fact S | For a ∈ A, b ∈ B exactly one beats the other in each list, so "a beats b in ≤ t−1 lists" iff "b beats a in ≥ m−t+1 lists". | yes |
| Step 0 | Empty side: the empty set dominates the empty set. | yes |
| Step 1 (t = 1) | C = list leaders of A, |C| ≤ m = C(m,1). If some b is undominated, each a_i beats b in no list, so b precedes a_i and hence all of A in every L_i; {b} → A, 1 = C(m,0). | yes |
| Step 2 (t = m) | Fact S turns it into the (1,m)-ABMT (B,A); bounds m = C(m,m−1) on the B side and 1 = C(m,m) on the A side. | yes |
| Base m ≤ 2 | Every t is 1 or m. | yes |
| Step 3 (scheme) | a = C(m−1,t), b = C(m−1,t−2) are defined for 2 ≤ t ≤ m−1. Index 1 is feasible with the empty set, so δA, δB exist. Only feasibility and maximality are used later, so the proof does not depend on any finer reading of Definition 2. | yes |
| Lemma M_B | δB < n: a set D ⊆ B, |D| ≤ b, all indices > δB, dominating A' = {y ∈ A : idx ≤ δB} = {idx < δB+1} satisfies condition 2 at δB+1, against maximality. δB = n: D is empty and A' = A is not (Step 0). | yes |
| Lemma M_A | Mirror image. | yes |
| Step 4 (exhaustive) | If Case I fails, some y ∈ B has δA ≤ idx(y) ≤ δB. δA < δB gives Case II at once; δA = δB forces the vertex at that index to be y ∈ B, so every A vertex with index ≤ δA has index < δB. | yes |
| Step 5, edge identity | u ∈ A', w ∈ B' gives idx(u) ≤ δB < idx(w), so u beats w in L1; "≥ t of L1..Lm" iff "≥ t−1 of L2..Lm"; induced lists keep relative order. | yes |
| Step 5, inner ABMT | G is a (t−1,m−1)-ABMT with 1 ≤ t−1 ≤ m−2; S(m−1) gives A3, |A3| ≤ C(m−1,t−1), or D ⊆ B', |D| ≤ C(m−1,t−2) = b. The second is exactly what M_B forbids. | yes |
| Step 5, cover and size | B = {idx ≤ δB} ∪ B'; under Case I the first part lies in B1, which C_A dominates. Size ≤ C(m−1,t) + C(m−1,t−1) = C(m,t). | yes |
| Step 6 | H = (m−t,m−1)-ABMT (B'',A''), 1 ≤ m−t ≤ m−2. Edge identity by Fact S. Alternatives: B3 with ≤ C(m−1,m−t) = C(m−1,t−1), or C ⊆ A'' with ≤ C(m−1,m−t−1) = C(m−1,t) = a, forbidden by M_A. Cover A = {idx ≤ δA} ∪ A'' with the first part in A2. Size ≤ C(m−1,t−2) + C(m−1,t−1) = C(m,t−1). | yes |
| Induction | Only S(m−1) is used; S(m−1) covers every t' including the boundary values via Steps 1-2. | yes |
| Remark on Fidler's cases | 2(a) and 2(c) with v ∈ A fall in Case I; 2(b) and 2(c) with v ∈ B fall in Case II. | yes |
| Corollary, edges | v* directly after v: for u ≠ v, u beats v* iff u beats v, and u* beats v iff u beats v. With m−t+1 = k, (u,v*) and (u*,v) are edges iff (u,v) ∈ E; (v,v*) is an edge. | yes |
| Corollary, projection | C → V*: for v ∉ C the dominating u is ≠ v, so (u,v) ∈ E. D → V: (v*,v) is not an edge, so the dominating u* has u ≠ v. C(2k−1,k−1) = C(2k−1,k). | yes |
| k = 3 chain | (3,5): (a,b) = (4,4); Case I inner (2,4), Case II inner (m−t,m−1) = (2,4), bounds (6,4). (2,4): inner (1,3) and (2,3). (2,3): inner (1,2) in both cases. 6 + 4 = 10. | yes |
| Section 4 table | 3, 10, 35, 126, 462, 1716; differences from Fidler 0, 2, 9, 34, 125, 461. Fidler's Corollary 2 arithmetic 1 + 5 + 6 = 12 rechecked. | yes |

I found no gap. The proof is self-contained given Definition 1.

Side check of the comparison bar (not a proof step): papers/crw_2504.20372v3.txt defines an α-dominating set by "at least an α fraction of voters prefer b over a", so with 2k−1 voters α > (k−1)/(2k−1) means at least k voters, and the condition is δ(K) < 1/(4k−2). Using the closed form δ(n) = n!/(2n·n^n)·Σ_{j<n} n^j/j! (it reproduces the paper's δ(2) = 3/8, δ(3) = 17/54, δ(4) = 71/256), I get min K = 37, 73, 122, 183, 257 for k = 3..7, as in CLAIM.md.

## 3. My own checkers (written before reading claim/check/)

### mycheck.c (C)
Coverage: n = |V| = 1..N, L1 = identity, L2..Lm all multisets (or all ordered tuples) of permutations, all 2^n splits (A,B). Per ABMT, by brute force over all subsets:
- edges from Definition 1; the theorem's statement directly (least dominating subset of each side);
- t ∈ {1,m}: the set of list leaders has ≤ m members and every vertex it fails to dominate dominates the whole other side;
- 2 ≤ t ≤ m−1: δA, δB from Definition 2; M_A and M_B over every subset of the forbidden region; Case I or Case II holds; in each holding case the L1 order, the edge identity pair by pair against the inner ABMT built from Definition 1 on L2..Lm, no witness of the excluded alternative, the allowed alternative within C(m−1,t−1) (checked directly, not by recursion), and for every scheme witness and every inner dominating set the union dominates the far side, with the smallest union within C(m,t) or C(m,t−1);
- "generic" mode: the same step logic for all (a,b) in {0..g}², since Lemma M, the case split and the covers do not depend on the binomial values.

Limit of these tests: for n ≤ 5 and m ≥ 3 the statement itself is trivially true (one side has ≤ 2 vertices, and either A → B or one vertex of B dominates A). What is tested without vacuity is the steps.

Outputs (failures = 0 everywhere except the mutant):

| run | ABMTs | failing | notes |
|---|---|---|---|
| (2,3) n ≤ 5 multisets | 237,302 | 0 | n = 5: caseI-only 108,792, caseII-only 108,792, both 216 |
| (2,3) n ≤ 5 ordered | 470,322 | 0 | |
| (2,4) n ≤ 5 multisets | 9,489,746 | 0 | n = 5: caseI-only 6,288,995, caseII-only 2,558,034, both 10,171 |
| (3,4) n ≤ 5 multisets | 9,489,746 | 0 | mirror counts |
| (2,4), (3,4) n ≤ 5 ordered | 55,518,946 each | 0 | |
| (2,5), (3,5), (4,5) n ≤ 5 multisets | 290,797,990 each | 0 | n = 5 both: 200,645 / 565,166 / 200,645 |
| (2,3) n = 6 multisets / ordered | 16,611,840 / 33,177,600 | 0 | beyond the folder's range |
| generic g = 3: (2,3), (2,4), (3,4) n ≤ 5 | 237,302 / 9,489,746 / 9,489,746 (×16 pairs) | 0 | (2,4): Lemma M non-vacuous in 25,306,142 step-runs |
| generic g = 4: (2,3) n = 6 | 16,611,840 (×25) | 0 | |
| generic g = 4: (2,5), (3,5), (4,5) n ≤ 4 | 281,830 each (×25) | 0 | |
| generic g = 1: (3,5) n = 5 | 290,516,160 (×4) | 0 | Lemma M non-vacuous in 393,435,590 step-runs |
| base cases (1,1), (1,2), (2,2), (1,3), (3,3), (1,4), (4,4), (1,5), (5,5) n ≤ 5 | 62; 4,282 ×2; 237,302 ×2; 9,489,746 ×2; 290,797,990 ×2 | 0 | |
| mutant: Lemma M asserted with bound +1 | (2,3) / (2,4) / (3,4) | 772 / 10,076 / 10,076 | expected to fail; first: "FAIL (Lemma M_B violated) t=2 m=3 n=5 A=6 lists: 03241 41320" |

The case split is needed: whenever Case I fails, the Step 5 cover identity B ⊆ B1 ∪ B' fails (e.g. (2,4) n = 5: 2,558,034 of 2,558,034 instances), and likewise for Case II.

### mycoro.py (Python)
Builds the starred lists, the k-majority tournament and the (k,2k−1)-ABMT (V,V*) from the definitions. Asserts the three edge identities; for every subset C: "C → V*" iff "C dominates T"; for every D ⊆ V* with D → V: the sources dominate every vertex; one of the theorem's alternatives exists.
- k = 2, n ≤ 5: 7,585 tournaments, 0 failures; non-dominating subsets 116,761.
- k = 3, n ≤ 4: 17,682 tournaments, 0 failures; non-dominating subsets 139,787.
- k = 1, n ≤ 6: 6 tournaments, 0 failures.
The tournament counts and both non-dominating counts equal what check/coro_check.py prints.

### myrand.c (spot check only; cannot pass anything by itself)
Random ABMTs, |A| = n/2, statement checked directly: (2,3) n = 10, 200,000 trials; (2,3) n = 14, 20,000; (2,4) n = 14, 20,000; (3,4) n = 14, 20,000; (3,5) n = 16, 3,000. 0 failures. Random instances are easy (least sizes ≤ 4), so this has little power.

## 4. REPRODUCE.md steps

| Step | Command(s) | Result | PROOF.md / CLAIM.md |
|---|---|---|---|
| 0 | shasum -a 256 -c SHA256SUMS.txt | 15 lines, all OK | agrees |
| 1 | cc -O2 -o thmB_exec thmB_exec.c | builds | — |
| 2 | ./thmB_exec 2 3 5 | TOTAL instances=237302 fails=0 | 237,302 |
| 2 | ./thmB_exec 2 4 5 ; 3 4 5 | 9489746 fails=0 each | 9,489,746 |
| 2 | ./thmB_exec 2 4 5 1 ; 3 4 5 1 | 55518946 fails=0 each | 55,518,946 |
| 2 (optional) | ./thmB_exec 2 5 5 ; 3 5 5 ; 4 5 5 | 290797990 fails=0 each | 290,797,990 |
| 3 | a−1: (2,3), (2,4), (3,4) | fails = 49176, 191288, 1395581 | agrees |
| 3 | b−1: (2,3), (2,4), (3,4) | fails = 49176, 1403362, 216951 | agrees |
| 4 | coro_check.py 2 1 5 | 7,585 tournaments, fails=0, "DONE all assertions passed" | 7,585 |
| 4 | coro_check.py 3 1 4 | 17,682, fails=0 | 17,682 |
| 4 | coro_check.py 4 1 3 and (optional) 4 4 4 | 470 + 475,020 = 475,490, fails=0 | 475,490 |
| 4 | coro_check.py 3 5 5 3000 11 | 3,000, fails=0 | agrees |
| 4 (optional) | coro_check.py 3 5 5 40000 21 ; 4 4 4 1000 12 | 40,000 and 1,000, fails=0 | agrees |
| 4b | coro_indep.py exhaust 2 6 | 1+3+21+300+7260+259560 = 267,145, all fail counters 0 | 267,145 |
| 4b | coro_indep.py exhaust 3 4 ; exhaust 4 4 | 17,682 ; 475,490, all 0 | agrees |
| 4b (optional) | coro_indep.py exhaust 3 5 --nmin 5 --part I 8, I = 0..7 | parts sum to 9,078,630, all 0 in 8 of 8 parts | 9,078,630 |
| 4b | negctl 2 5 ; 3 4 ; 4 3 | 12 NEG-SUMMARY lines (above, lower, bottom, top for each k), each "control DETECTED" | agrees |
| 5 | binom_table.py | 3, 10, 35, 126, 462, 1716 against 3, 12, 44, 160, 587, 2177; m = 5 row (3,10,12), (4,5,7) | agrees |

Every negative control in step 3 fails at "maximality contradiction (excluded alternative has a witness)", as PROOF.md says.

Cross-agreement between independently written programs: the folder's top-level "both" counts and "caseII-only" counts equal mine exactly ((2,3) n = 5: 108,792 / 108,792 / 216; (2,4) n = 5: caseII-only 2,558,034, both 10,171; (2,5): 43,806,500 / 200,645; (3,5): 135,896,867 / 565,166; (4,5): 228,351,755 / 200,645). The folder's caseI-only counts are larger because they include inner recursion levels.

Determinism: two runs of ./thmB_exec 2 4 5 and two runs of coro_check.py 3 5 5 3000 11 gave identical output apart from cpu times.

check/thmB_exec.c, read after my own run, does what PROOF.md section 5 describes: exact δ by brute force, re-check at δ+1, both branches when both cases hold, pairwise edge identity, exhaustion of excluded witnesses, recursion, cover identities, independent final recount.

## 5. Errata (documentation only; no proof step or exhaustive count affected)

1. PROOF.md section 5 cites "23,870 seeded random tournaments at n ≤ 14" for check/coro_indep.py, but REPRODUCE.md gives no command or seeds for them, so that one count cannot be re-obtained from the folder. It is a spot-check figure; every exhaustive count was reproduced.
2. PROOF.md section 5 opens with "Programs in check/ (written by the re-deriving session ...)", while check/coro_indep.py was written by a different session (as the same section and CLAIM.md say).
3. PROOF.md says "Strong induction on m"; only S(m−1) is used.
4. check/thmB_exec exits with status 0 even when fails > 0; negative controls must be read from the "fails=" text (REPRODUCE.md does say this).
5. Strength of the finite checks, for the record: at n ≤ 5 the theorem's statement is trivially true, so the runs test the steps, not the statement. At the binomial parameters for (3,5), n ≤ 5, Lemma M's exclusion is never exercised (my count: 0 instances with any dominating set in the forbidden region), and the folder's inner recursion levels only ever take Case I. PROOF.md labels these runs NUMERICAL and does not rely on them; my generic-parameter runs exercise the same logic without vacuity.

## 6. Verdict

The claim is a written proof. I re-derived every step (base cases, scheme, Lemma M, case split and its exhaustiveness, both inner ABMTs with their thresholds, covers, Pascal, the 2-product corollary, the k = 3 chain) and each holds. My own exhaustive step checks and corollary checks found 0 failures and my mutant control fails as it should. All REPRODUCE.md steps ran, and every count they cover matches PROOF.md and CLAIM.md; the one figure with no command is erratum 1. No mismatch, no missing object, no non-determinism.

pass: true
