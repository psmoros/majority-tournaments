(Saved by the run's main session (the lead session of run 2026-11-30-1805; sibling folder 2026-11-30-1814), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-11-30T20:34:03Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# CRITERION skeptic, claim folder runs/2026-11-30-1814/claim (Basic: F(3) >= 5)

context: subagent (Claude Agent tool, model fable = Fable 5.2), a fresh context started by the run's lead session; it saw only a copy of claim/

## What I did

- Read CLAIM.md, PROOF.md, REPRODUCE.md, CORRECTIONS.md, status/STATUS.md, check/SOURCES.txt and the code in check/.
- Ran REPRODUCE.md steps 0 to 4 from my copy. Every output line matched the expected text (timings aside), and every exit status was 0. The sha256 of the four data files and of the nine listed check files equal the values in REPRODUCE.md step 0 and check/SOURCES.txt.
- Wrote my own exact re-check from PROOF.md alone (standard library, fractions; not in claim/). Results:
  - All 4,095 entries of data/certs4.json satisfy the hypotheses of Lemma 2.1: admissible pieces, lambda >= 0 with sum 1, mu >= 0, and identity (*) on all 21 coefficients. Failures: 0. Maximum c = 225/236.
  - JSON types: every rational is a string and every piece entry is an integer. Problems: 0.
  - Completeness without any canonical-form function: the full S_4 x S_5 orbits of the 4,095 listed representatives are pairwise disjoint, have the listed sizes, and cover all 24^5 = 7,962,624 tuples (0 uncovered).
  - Burnside count with my own formula: 4,095.
- Mutation tests of check/verify_certs.py with four corrupted certificate files: a lowered bound with the constant term re-balanced, an inadmissible piece, a deleted orbit, and a trivial "c = 0" certificate. All four were rejected with exit status 1, so the verifier is not vacuous.
- Floating-point sanity search, independent of the type decomposition. It is not evidence for the proof, only a search for a contradiction.
  - 12,000 random 4-tuples of the simplex: maximum V 0.857.
  - 8 hill climbs from random starts: maximum 0.9468.
  - Hill climb from data/extremal_config.txt: no value above 0.95339 = 225/236.

## Clause-by-clause judgement (Basic rung, read literally)

1. "F(3) >= 5 by a computer-assisted proof." MET. I re-derived each step of the chain and found no gap.
   - Statement C gives 4,095 certificates covering every orbit.
   - Lemma 2.1 (weak duality written out) with Lemma 1.3, direction (<=) only, and Lemma 1.4 (symmetry) give V <= 225/236 on the closed polytope K_S of every one of the 24^5 types, hence on every strict region R_S.
   - Lemma 3.1 constructs a finite tie-free c-net for any c < 1. Its margin and perturbation arguments are correct; c >= 1/2 gives |A| >= 5.
   - Lemma 4.1: for any 4 distinct net points, an optimal beater x* with sum <= c is strictly dominated coordinatewise by a net point z. That z is above each u_j for at least 3 voters, so it lies outside U and beats all of U.
   - Lemma 0.4 then gives gamma >= 5.
   - The definition of F(3) (five linear orders, arc iff at least 3 voters, dominating set) is the ABKKW one, and the remark on the reverse convention is correct.

2. "EVERY order type of four points in five coordinates that the reduction needs." MET, with no hidden restriction. Route R1 needs every non-empty type, with-source types included. The certificates cover all 24^5 types, empty ones included, so no emptiness decision and no source or no-source case split enters the proof. The quantifier "any 4 distinct points of the net, in any labelling" is handled explicitly in the quantifier audit of Section 4.

3. "Enumerated exhaustively up to relabelling points and coordinates, with a proof that the orbit list is complete." MET. PROOF.md Section 5 items 1 and 2 give the argument: the canonical form lies in the orbit, and every one of the 98,280 multisets, and with --full every tuple, maps to a listed representative. check/verify_certs.py part (a) and check/verify_complete.c execute it. My own orbit-union check and Burnside count agree: 4,095 orbits, sizes summing to 7,962,624.

4. "Has linear-program value at most c < 1." MET. The LP is displayed in Section 2: max over K_S of the minimum of the admissible piece functions, which equals max over K_S of V by Lemma 1.3. The largest certified bound is 225/236 < 1. The verifier fails if the maximum over all closures is not < 1.

5. "Each with an exact rational dual certificate checked by a verifier that uses only Python fractions and no LP solver." MET. check/verify_certs.py imports only sys, json, gzip, itertools, math, time and fractions, runs under `python3 -I`, rebuilds every piece function from the type alone, and compares exact coefficients. It reported 4,095 valid certificates. "Each" is per orbit representative, which is what "up to relabelling" in the criterion means; Lemma 1.4 transfers the bound to the whole orbit.

6. "Two independently written enumerators agree." MET, with one caveat.
   - check/enumerate_orbits.py (Python with numpy) and check/enum_orbits.c (C) both produce the same 4,095 representatives with the same sizes. I re-ran both; the C output is byte-identical to data/orbits4_c.txt.
   - Caveat: that the two programs had different authors is an attestation in check/SOURCES.txt and in the file headers. I cannot verify it from the folder.
   - The two share no code, but both follow the same canonical-form convention "fixed by the run lead" and the same brute-force idea. They are independent as implementations, not as methods.
   - The agreement does not rest on that convention. check/enum_uf.c (union-find, no canonical form), the Burnside count and my own orbit-union check give the same list and the same count.

7. "The reduction lemma is written out in full and survives the panel." Written out in full: yes (Lemma 4.1, with Lemmas 0.4, 1.1, 1.3, 1.4, 2.1 and 3.1 all proved in the file). From this lens it survives: I found no missing case and no stretched definition. Whether it survives the whole panel is for the other two skeptics as well.

## Hidden quantifiers and stretched definitions looked for and not found

- The tournament is not explicit. It is the majority tournament of a generic net of 27,845,146 points that is not written out. Basic does not ask for an explicit profile, and CLAIM.md says plainly that nothing is claimed for Good.
- Only the (<=) direction of Lemma 1.3 is used for the Theorem. The zero-threshold convention (r_i = 4 covers no point) is the same in PROOF.md and in the verifier.
- The sharpness statements (225/236 attained, exact value for every orbit, counts of empty and non-empty orbits, source split) are supplementary. The verifier and check/eval_V.py check them, but they are not part of the Basic criterion and the Theorem does not use them.
- The D3 paragraph of CLAIM.md is numerical and labelled so. It is not used by route R1 and is not part of what I confirm.

## Text blemishes (no effect on the mathematics; should be fixed in wording)

- CLAIM.md, Files: "No LP solver is used by any check". REPRODUCE.md, Requirements: "No LP solver is used anywhere". Both are literally contradicted by check/d3_numeric.py, which calls scipy linprog (HiGHS). That file is supplementary, is in no REPRODUCE step and enters no decision. The sentences should say "by any check that the proof or REPRODUCE.md uses".
- CORRECTIONS.md says "the twelve check-file hashes of check/SOURCES.txt". The twelve rows are eight check files and four data files, and a thirteenth row (d3_numeric.py) was added. This is a wording slip only.

## CORRECTIONS.md

I could not compare with the earlier folder, which is outside my copy. What I checked:

- The seven listed edits are textual.
- T1: C(112,5) - C(107,5) = 27,845,146 is correct (C(112,5) = 134,153,712), and N = 108 is the least N with 5/N < 11/236. The size remark has no logical role.
- T4: the displayed dual is the correct LP dual, and Lemma 2.1 is its weak duality.
- T5: the point with all coordinates 1/5 lies in every K_S.
- T2, T3, T6 and item 7 are documentation.
- The hashes of all data and check files equal those recorded inside this folder. That they equal the earlier folder's hashes is asserted, not checkable here.

None of the listed edits changes the mathematics.

## Null model

None applies. The claim is an exact proof, not a statistical detection. The nearest analogues are the mutation tests (the verifier rejects wrong certificates) and the numerical search for a counterexample to V <= 225/236 (none found).

## Non-subsumed

- Against published work: the two status pages give 4 <= F(3) <= 12 and no F(3) >= 5. Novelty beyond these pages is the novelty skeptic's question, not confirmed here.
- Against the workspace's own unpublished explicit-profile proof of the same inequality (disclosed in status/STATUS.md; I have not seen it): the headline inequality F(3) >= 5 is the same.
  - The ladder defines Basic by its method and deliverable: certified LP bounds for every 4-point order type plus the net lemma.
  - Neither deliverable implies the other. An explicit profile does not give the statement "every four points of the 4-simplex have a common 3-of-5 beater of cost at most 225/236". This claim gives no explicit profile.
  - The sibling result is the authors' own unpublished work, not prior art.
  - I therefore judge Basic a genuine, non-subsumed enumerated partial win.
  - Condition: the two claims must not be reported as two separate new bounds. The inequality F(3) >= 5 is one result with two proofs. If the explicit-profile claim stands, this claim's independent content is a second, computer-assisted proof and the certified constant 225/236.

confirmed_scope: There is a five-voter (3-majority) tournament with no dominating set of size at most 4, hence F(3) >= 5, proved (Basic rung only) by the Alon-Brightwell-Kierstead-Kostochka-Winkler simplex-net argument applied to 4-sets as written out in PROOF.md together with 4,095 exact rational dual certificates, one for each S_4 x S_5 orbit of the 24^5 order types of four points in five coordinates (orbit list verified complete), which show that every four points of the 4-simplex have a common 3-of-5 coordinate beater of total cost at most 225/236 < 1; the tournament is a non-explicit generic net of about 2.8e7 points, and neither novelty against the literature nor anything beyond a second proof of an inequality that the same workspace also holds by an unpublished explicit profile is confirmed here.

pass: true
