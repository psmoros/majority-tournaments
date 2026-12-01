(Saved by the run's main session (the lead session of run 2026-11-30-2246), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-12-01T01:53:51Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# CRITERION skeptic: majority-tournament-f3 (Q33), repair folder 2026-12-01-0102 of run 2026-11-30-2246

context: subagent started by the run's lead session (Agent tool), model Fable 5.2 (fable)
written: 2026-12-01T01:28Z. Seen: the claim folder and the folder's pre-registration only. No attempts, no other panel file, no web request.

## Verdict in short
- The written proof of Theorem B and of its corollary is correct by my own line-by-line reading.
- Pre-registered items 1 and 2 are met literally, with the reading of the labels stated below.
- F(3) <= 10 meets the upper-bound form of the Best rung ("F(3) <= 11") literally.
- Nothing in the folder's sources subsumes it.
- Items 3 (breaker and panel) and 4 (novelty) are not mine to judge.

## 1. The ladder, read literally
- The Best rung reads "F(3) >= 6, or F(3) <= 11". A correct F(3) <= 10 implies F(3) <= 11, so the second disjunct is met. The claim says nothing about lower bounds, and the Basic, Good and side rungs are not addressed. That agrees with "Not claimed here".
- The pre-registration says the workspace already banked F(3) <= 11 in an earlier run. So this claim does not open the rung for the first time. It is a strict strengthening (10 < 11) with its own scope sentence, exactly as the "Relation to the ladder" paragraph registers it. The gate should not count it as a second, independent Best-rung win.
- Subsumption by the sources in papers/:
  - Fidler 2011 states F(3) <= 12 (Table 1, Corollary 2). I checked the quotes against papers/fidler2011.txt.
  - ABKKW 2006 gives only the asymptotic Theorem 4 and F(3) >= 4.
  - Ai-Yi 2026 cites Fidler for small k.
  - Charikar-Ramakrishnan-Wang Remark 1 implies F(k) <= min{K : delta(K) < 1/(4k-2)}. I recomputed this with exact fractions from the closed form delta(n) = n!/(2 n^(n+1)) * sum_{j<n} n^j/j!, which reproduces the paper's printed delta(2) = 3/8, delta(3) = 17/54, delta(4) = 71/256. The result is 37, 73, 122, 183, 257 for k = 3..7, the same with a strict or a non-strict inequality, as CLAIM.md says.
  - So 10 < 37 and 35 < 73: not subsumed for k = 3, 4. For k = 5, 6, 7 the implied bound (122, 183, 257) is below C(2k-1,k) (126, 462, 1716).
- CLAIM.md and PROOF.md section 4 say this themselves ("smallest explicit bound among these sources only for k = 3 and k = 4; for k >= 5 the bound implied by Charikar-Ramakrishnan-Wang is smaller"). I find no over-claim about k >= 5.
- For NOVELTY: Ai-Yi and Charikar-Ramakrishnan-Wang both cite Bourneuf-Charbit-Thomassé for an O(1/eps^2) bound. That paper is not in the folder and its explicit constant is not evaluated. Charikar-Ramakrishnan-Wang describe their own guarantee as quantitatively sharper.

## 2. One result or a bundle
One result. The claim sentence is one theorem (Theorem B, all 1 <= t <= m), its corollary (t = k, m = 2k-1 through the 2-product) and one named instance (k = 3). Each part follows from the one before, and no part needs separate evidence. The comparison numbers in CLAIM.md are context, not part of the claim sentence. The rule and the ladder quoted in CLAIM.md are byte-identical to the pre-registration (cmp on the extracted blocks).

## 3. Item 1: the written proof (PROOF.md)
My reading of every step:
- **Section 1 (KNOWN).** Definitions 1 and 2, the note after Definition 1, Proposition 1, Lemma 1's 2-product text, Eq. (1), and the definitions of a k-majority tournament, a dominating set and F(k) all match papers/fidler2011.txt word for word. The scheme parameters a = C(m-1,t), b = C(m-1,t-2) are Fidler's (F*(t,m-1), F*(m-t+1,m-1)) with F* = C.
- **Step 0 (empty sides).** Correct under the vacuous reading of Fidler's "for every v in B there exists u in A".
- **Step 1 (t = 1; KNOWN, Fidler Theorem 1 case 1, reproduced in full).** Correct. Sizes are m = C(m,1) and 1 = C(m,0).
- **Step 2 (t = m).** Correct by the note after Definition 1. Sizes are C(m,m-1) = m and C(m,m) = 1.
- **Induction frame.** S(1) and S(2) follow from Steps 1 and 2. For m >= 3, t in {1, m} is handled by Steps 1 and 2 and 2 <= t <= m-1 by Steps 3 to 6, using only S(m-1). The split of t is exhaustive.
- **Lemma M.** Correct, including the edge cases:
  - delta_B = n: then D is empty and A' = A is non-empty.
  - A' empty with delta_B < n: impossible, because the empty set would make delta_B + 1 feasible. The lemma's own argument covers this.
- **Step 4.** The Case I / Case II split is shown exhaustive, with the sub-split delta_A < delta_B or delta_A = delta_B. I re-derived it.
- **Step 5.**
  - The inner (t-1, m-1)-ABMT has 1 <= t-1 <= m-1. The edge identity holds because A' lies above B' in L_1.
  - Alternative (ii) of S(m-1) is exactly a witness for delta_B + 1, so Lemma M excludes it.
  - The cover B = {idx <= delta_B} ∪ B' is correct, and the first part lies in B_1 by the Case I condition.
  - The size is C(m-1,t) + C(m-1,t-1) = C(m,t).
  - An empty B' is harmless.
- **Step 6.** The mirror, with 1 <= m-t <= m-2. I checked the index arithmetic C(m-1,m-t) = C(m-1,t-1) and C(m-1,m-t-1) = C(m-1,t). The size is C(m-1,t-2) + C(m-1,t-1) = C(m,t-1).
- **Corollary.**
  - Edges of the (k, 2k-1)-ABMT (V, V*) on the product lists: (u,v*) iff (u,v) for u != v; (v,v*) always; (u*,v) iff (u,v), since m-t+1 = k. Correct.
  - Both alternatives of Theorem B project to a dominating set of size at most C(2k-1,k) = C(2k-1,k-1). In the first, u != v because v is not in C. In the second, u != v because (v*,v) is not an edge.
  - The proof applies Theorem B directly and does not need Fidler's intermediate bipartite function to be well defined. The chain is Eq. (1) written out.
- **Quantifiers checked.**
  - All 1 <= t <= m, including t = 1, t = m, m = 1, 2.
  - Empty sides.
  - Lists may coincide; nothing uses distinctness.
  - Finite V: indices 1..n are used, and Fidler's k-majority tournaments are finite by definition.
  - k >= 1, with k = 1 being Step 1 at m = 1.
  - F(k) as a supremum over all finite k-majority tournaments.

  I found no hidden quantifier and no stretched definition.

Labels, literally:
- Section 1 is KNOWN with quotes. Section 2 is headed PROVED-HERE. Step 1 is KNOWN with its citation and is also reproduced. Lemma M, Step 5, Step 6 and the Corollary carry their own labels.
- Steps 0, 2, 3 and 4 carry no label of their own. They inherit PROVED-HERE from the section heading "2. Theorem B (PROVED-HERE)", and each is argued in full in the text.
- The binomial identities and the two conventions on empty sets are listed under the KNOWN heading without a source. They are elementary and are asserted numerically in check/binom_table.py and check/thmB_exec.c.
- I read item 1 as met on this basis. No step rests on "no counterexample found", and section 5 says the finite checks are not used as proof. If the gate requires a label on every numbered step separately, Steps 0, 2, 3 and 4 are where that reading would bite.

## 4. Item 2: the programs (all run by me from a copy of the binary built in my work area; SHA256SUMS.txt all OK)
- **check/thmB_exec.c, as read.**
  - It computes delta_A and delta_B exactly: every index from n down, all subsets.
  - It re-checks maximality at delta + 1 and asserts Case I or Case II.
  - It checks the inner edge identity pair by pair.
  - It exhausts every candidate witness of the excluded alternative (Lemma M) at the full size b or a.
  - It asserts inner side, subset, size and cover, and checks the output against the edges at every level.
  - A separate recount (final_check) checks the top-level output.
  - Enumeration is n = 1..5, L_1 = identity, L_2..L_m all multisets (non-decreasing index tuples), all 2^n splits including empty sides. The instance counts agree with my hand count for (2,3): 2 + 12 + 168 + 4,800 + 232,320 = 237,302.
- **Required runs.**

  | (t,m) | ABMTs | failures |
  |---|---|---|
  | (2,3) | 237,302 | 0 |
  | (2,4) | 9,489,746 | 0 |
  | (3,4) | 9,489,746 | 0 |

- **Optional runs.** Ordered tuples: (2,3) 470,322; (2,4) 55,518,946; (3,4) 55,518,946; all 0 failures. (3,5) multisets: 290,797,990 ABMTs, 0 failures. The optional (2,5) and (4,5) runs were not run.
- **Negative controls** (scheme parameter lowered by one at every level). All six fail, and every failure is of the kind "maximality contradiction (excluded alternative has a witness)". The counts equal PROOF.md's.

  | (t,m) | a lowered | b lowered |
  |---|---|---|
  | (2,3) | 49,176 | 49,176 |
  | (2,4) | 191,288 | 1,403,362 |
  | (3,4) | 1,395,581 | 216,951 |

- **Second program, check/coro_indep.py, as read.** It shares no code with check/coro_check.py: bitmask subset tables against dict-based lists, different functions, no imports between them. It checks:
  1. that the (k, 2k-1)-ABMT on the product lists has exactly the edges of Fidler's Lemma 1;
  2. that every subset C of V with C -> V* dominates T, and every D of V* with D -> V projects to a dominating set, with the converse equivalences recorded;
  3. that one of the theorem's alternatives exists within the bound, with the projection re-checked from the lists.

  That is what the item asks: the corollary's reduction on small tournaments.
- **coro_indep.py runs.**
  - Exhaustive, all with fail1 = fail2 = fail3 = 0 and both non-equivalence counts 0: k = 2, n <= 6 (267,145 tournaments); k = 3, n <= 4 (17,682); k = 4, n <= 4 (475,490); and the optional k = 3, n = 5 in 8 parts (9,078,630 in total).
  - Negative controls for k = 2, 3, 4: all four wrong products are detected.
- **check/coro_check.py.** The four listed step-4 commands all end "DONE all assertions passed" with 0 failures. Its optional runs were not run.
- **check/binom_table.py.** It reproduces Fidler's Table 1 (3, 12, 44, 160, 587, 2177) from his Theorem 2 and prints 3, 10, 35, 126, 462, 1716.
- **Authorship.** CLAIM.md "Files" states that check/thmB_exec.c, check/coro_check.py and the proof text come from one session and check/coro_indep.py from a different session, written from Fidler's definitions without reading the other programs. The header of check/coro_indep.py says the same. This is the form the item requires, and the code is consistent with it. I cannot verify authorship from the folder: it is an attestation, with no session record in claim/. The gate should check it against the lens record. I accept it for the criterion reading.

What the finite checks do and do not show:
- At |V| <= 5 the top-level size bounds are mostly not binding. In the corollary checks at k >= 3, C = V always satisfies the bound, and at k = 2, n <= 6 the minimum is at most 2.
- The checks therefore test the deduction's steps and the reduction's edge and projection identities, not the tightness of the bound. Lemma M is tested non-vacuously, and the controls fail exactly there.
- The claim does not present the checks as more than that.
- My own brute-force test of the theorem's statement (random lists, all splits, no proof steps) found 0 counterexamples in 383,328 ABMTs: (2,3) at n = 7, 8, 9 and (2,4), (3,4) at n = 10. It met no tight case, so it is weak corroboration only.

## 5. Null model
Not applicable. The claim is a proof with exhaustive finite checks of its steps, and no statistic is compared with chance. I agree with the pre-registered null_test line. The negative controls play the liveness role and they fire.

## 6. Defects found (none changes the verdict)
- The first sentence of PROOF.md section 5 says the programs in check/ were "written by the re-deriving session". That contradicts its own bullet for check/coro_indep.py and CLAIM.md "Files". It is a wording slip left from the earlier folder.
- PROOF.md section 5 cites "23,870 seeded random tournaments at n <= 14" for check/coro_indep.py. REPRODUCE.md gives no command or seed for it. The figure is supplementary, not required by item 2, and not reproducible as written.
- Steps 0, 2, 3 and 4 have no label of their own (see section 3).
- Authorship of the second program is attested, not evidenced, inside claim/.

## 7. Not judged here
- Item 3: no breaker verdict is in the claim folder. The breaker's survive verdict and the panel result are the gate's to check.
- Item 4: novelty belongs to the NOVELTY skeptic. I can only say that no source in papers/ or status/ states F(k) <= C(2k-1,k), F(3) <= 10, or the recursion without the "+1".

confirmed_scope: PROOF.md contains a complete proof, which I re-derived step by step and found correct, that for all 1 <= t <= m every finite (t,m)-asymmetric bipartite majority tournament (A,B) in Fidler's sense (lists may coincide, sides may be empty) has at most C(m,t) vertices of A dominating B or at most C(m,t-1) vertices of B dominating A, hence that every finite k-majority tournament has a dominating set of at most C(2k-1,k) vertices for every k >= 1 and in particular F(3) <= 10, which meets the upper-bound form of the Best rung (F(3) <= 11, already banked by the workspace) and is below Fidler's published 12, while for k >= 5 the bound is weaker than what Charikar-Ramakrishnan-Wang's Remark 1 implies; the finite programs test the proof's steps only for |V| <= 5 and the corollary's reduction only for n <= 6, the second program's separate authorship is attested and not verified here, and novelty and the breaker condition are judged separately.

pass: true
