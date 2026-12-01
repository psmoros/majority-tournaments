(Saved by the run's main session (the lead session of run 2026-11-30-2246), verbatim, from the subagent's returned text (its SubagentHandback, the part between the PANEL FILE markers), at 2026-12-01T01:53:51Z; model: Fable 5.2 (Agent tool, model fable); no opus fallback was needed.)

# Panel: CRITERION skeptic (run 2026-11-30-2246, claim k = 4, route L(b))

context: subagent started by the run's lead session (Agent tool), model Fable 5.2 (fable)
Fresh context. I saw only the claim folder and the folder's pre-registration (PREREG). I did not read attempts/ or other panel files. No web access was used. All file names below are relative to claim/.

## What I was asked to decide
Whether the result literally meets the quarry's ladder or one named, pre-registered partial win, and whether each of PREREG "How it is checked" items 1-5 holds when read literally.

## Which criterion is met
- The result is NOT a rung of the quoted ladder about F(3): it shows nothing on Basic, Good or Best (F(3) >= 6 is not shown and not claimed). The side rung "F(k) >= 5 for some k <= 23" is implied but is not what is claimed.
- The named win is the lead's rule L, route (b), for the single k = 4, as quoted in CLAIM.md and PREREG (frozen in run 1805 per those quotations; I cannot see that run's file and take the quotation as given).
- Rule L(b) read literally against the folder:
  - "some (2k-1)-voter k-majority tournament has property S_5": PROOF.md Theorem, for seven voters and 4-of-7 majority. Yes.
  - "every order type ... that the written reduction needs": the reduction needs exactly the no-source types of t = 3, 4, 5 points in 7 coordinates (Lemma 5.2 and Lemma 6.3 Case 3); these are the census. Yes.
  - "exact rational certificate checked by a verifier that uses only Python fractions and no LP solver": check/verify_k4.py imports sys, itertools, math, fractions (and collections under --complete); no solver, no floats in any test. Yes.
  - "enumerated exhaustively ... with a proof that the orbit list is complete": Lemma 3.2 plus the canonicity tables and the labelled counts. Yes.
  - "two independently written enumerators agree": see item 3.
  - "the reduction (net or product) lemma is written out in full": PROOF.md Sections 0-7. Yes.
- One claim, not a bundle: k = 4 is the only k named; "F(k) >= 6 for every k >= 4" is the monotonicity consequence that rule L explicitly allows to be stated, and PROOF.md Section 7 also proves it directly (append k - 4 order/reverse pairs).

## Items 1-5, judged literally

### Item 1 (certificates): met, with one deviation in the letter for run5
- t = 3: I ran `verify_k4.py 3 99/100 object/cert_t3.txt --complete`: lines=7, bad=0, max bound 171429/200000, PASS.
- t = 4: I ran the same for object/cert_t4.txt: lines=11800, bad=0, max bound 912133/1000000, PASS. Both files have exactly 7 indices on every line.
- t = 5, as recorded in the folder: object/results/pyv/ has 798 rows (run6), every row sha_match True, PASS, verify_lines = orbits, summing to 146,381,586 lines; object/results/r5verify/ has 151 rows (run5), summing to 3,121,130 lines. Total 149,502,716, 0 failing rows, largest bound 987017/1000000. I recomputed these sums myself and ran check/final_check.py (last line PASS, failed conditions 0).
- t = 5, re-run by me: 28 distinct chunks (17 run6, 11 run5) holding 3,287,286 lines, which is 2.2% of the lines. 6 chunks were REPRODUCE.md step 6, 22 were drawn with my own seeds, and I added the two chunks with the largest recorded bounds ((16,31) at 987017/1000000 and (6,34) at 987009/1000000). Every row: regenerated stream sha256 equal to the recorded one, verify_k4.py PASS with lines = orbits, join True, canonicity 0 defects. This is a spot check; I did not re-run the full 16 CPU-hour pass.
- Verifier soundness: I checked verify_k4.py line by line against Lemma 2.1 (it matches) and Lemma 2.1's proof (correct, including negative u_j, which occur). Five planted defects (weakened u, weight sum off by one, a type with a source, an inadmissible piece, a failing tail inequality) all gave FAIL. A second checker that I wrote from PROOF.md Sections 1-2 gave 0 failures and the same maximum bounds on cert_t3.txt, cert_t4.txt and on two regenerated t = 5 chunks (5,987 and 49,684 lines).
- Deviation in the letter: PREREG says the regenerated t = 5 lines "must match the sha256 recorded in the census ledgers (runs 1805 run5 and run6) before verification". For run6 this holds literally. For run5 (151 chunks, 2.1% of the lines) the ledger hash is of a gzip file, which no regeneration can reproduce. What was done instead: the stored gzip file has the ledger hash, verify_k4.py ran on its decompressed stream, and a fresh regeneration equals that stream byte for byte (object/results/r5regen/). The gzip files are not in the folder, so a reader can re-check only the last link; I did so on 11 run5 chunks (all True). I judge the clause met in the only sense a gzip hash allows, and it gives the claim no freedom (any stream that joins the enumerated list and passes verify_k4.py proves the chunk). The gate may read it more strictly; it should be recorded as a wording error of PREREG.
- Disclosed leniencies of verify_k4.py in t = 5 mode (size column ignored, duplicates and empty files pass, tuple length unchecked) are closed by the join tables, the canonicity tables and the lines = orbits condition; final_check.py enforces all three per chunk (I read its code).

### Item 2 (completeness): met
- object/results/canon/: 949 rows, all PASS with 0 defects in every column; lines sum 149,502,716; sizes sum 77,158,029,312,000. check/canon_all.py is standard library only and checks canonical form, no source, orbit size, chunk key and strict increase per line; distinct chunk keys give distinctness across chunks.
- The labelled count 77,158,029,312,000 is produced by check/t2_counts.py, check/enum_indep/burnside.py and check/final_check.py's own DP (I ran all three). A fourth count that I wrote myself gives 21,000 / 688,128,000 / 77,158,029,312,000, and my brute-force count for t = 3 gives 21,000.
- t = 3, 4: verify_k4.py --complete reports 7 and 11,800 distinct canonical representatives, size sums 21,000 and 688,128,000, match=True.
- The orbit-size formula and the canonical-form invariance used here are proved in PROOF.md Section 1 ("Encoding"); I checked both arguments.

### Item 3 (two enumerators): met
- I ran both in full. enum7 (check/enum7.c): 149,502,716 no-source orbits, labelled 77,158,029,312,000; its per-chunk table is byte-identical to object/results/enum/chunks_t5_enum7.tsv. The second enumerator (check/enum_indep/enum.c): same totals; its table is byte-identical to chunks_t5_indep.tsv. My own diff of the two tables: all 949 chunks agree on orbits, labelled sum and hashsum; neither has a chunk the other lacks. So the per-chunk agreement PREREG requires is covered, and more strongly than by counts alone.
- Burnside (no enumeration) gives 149,502,716 as well.
- Authorship statement in CLAIM.md: adequate as a statement. It names the two sessions and lenses, says the second was written "from the definition alone, without opening enum7.c or any other enumerator" (this covers enum7b.c), and discloses that the second session saw the three expected line counts beforehand. I cannot audit sessions. What I can see supports it: the two programs differ in design (orderly depth-first generation with prefix pruning and count arrays, against five flat nested loops with nibble-packed counters and a full canonicity test), in permutation indexing and in output. Knowing three totals cannot produce 949 matching hashsums. Limit: both authors are sessions of the same model family, and the shared canonical form came from the brief.

### Item 4 (reduction written in full, labels): met in substance, two form defects
- I checked every step: Lemma 0.4, 1.1, 1.2, 2.1, 3.1, 3.2, 4.1 (net existence and genericity by perturbation), 5.1, 5.2, 6.1, 6.2, 6.3 and Section 7. I found no gap.
- Labels: every lemma carries PROVED-HERE or KNOWN with a quotation. Form defects: (1) Definition 0.3 has its citation and quotation but no tag; (2) the "Encoding" paragraph (two facts used by Lemma 3.2) and the "Lexicographic product" paragraph (linearity of the seven orders) are proved inline but carry no tag. By the file's own convention these are PROVED-HERE. A third label, COMPUTED, marks the finite inputs (the census, the counts, S_4 of the profile); these are the program-checked inputs of items 1, 2 and 5, not deduction steps.
- The Ai-Yi quotation for monotonicity cannot be checked from the saved abstract page (it shows title, authors, v1 and v2 only); the step is also proved in one line here, so nothing rests on it.
- Breaker and panel: no breaker verdict is visible inside claim/ (only traces: check/s4check.c is headed "lens breaker-proof", check/joinall.py says it closes a breaker finding). The gate must check that verdict and the panel.

### Item 5 (the product's input): met, fully re-run
- sha256 of object/orders_n800.txt is b8a8c4e9...ab44 as pre-registered.
- check/s4check.c (C): n=800, 16,938,959,800 4-sets checked (= C(800,4)), without common beater = 0; pairs where 4-of-7 of P7 differs from 3-of-5 of P5: 0.
- check/chk5.c (C, a different program): unbeaten 0, s2viol 0, s3viol 0, s4viol 0.
- check/t10_p5p7.py: five permutations of 0..799, 319,600 pairs, 0 mismatches, PASS.

## Hidden quantifiers and definitions
- All no-source sets of 3 to 5 points: covered for every labelling by orbit transport (Lemma 1.2, 3.1) and completeness (Lemma 3.2).
- Sets with a source: never use the census; Case 2 of Lemma 6.3 uses S_m of the clone tournament with m <= 4.
- t <= 2: one block uses Lemma 5.1 (needs c >= 4/7; c = 99/100); a 2-set always has a source.
- Generic or tied: the net is generic, so all seven orders are linear; the certificates hold on closures, which include ties, so no realisability question arises.
- "Dominating set" and S_5: ABKKW's definitions; each constructed beater is shown to lie outside the 5-set; the product has more than 5 vertices, so S_5 is not vacuous and gives minimum dominating set >= 6.
- Finite or infinite: the product is finite (finite net times 800); F is a supremum over finite tournaments, so one tournament gives the lower bound.
- Orientation: the profile is read best first by both C checkers, the Python check and the product; the census uses rank 0 = lowest and "above" = larger value; the conventions agree where they meet.
- k >= 4: only the monotonicity consequence; nothing else is said for k >= 5.
- Not shown: F(4) >= 7, an explicit profile, the true maximum of the beater cost, anything about F(3).

## Null model
Not applicable. The claim is a proof whose finite input is decided exactly by deterministic programs; no statistic is compared with chance. I agree with the null_test line of PREREG.

## Other observations
- PREREG discloses that the verification and canonicity passes were started a few minutes before the freeze (22:48Z and 22:50Z against 22:55:49Z); the stored tables' time columns fit this. Harmless for a deterministic check.
- REPRODUCE.md step 6: the awk line selects three run5 chunks, the text and expected output list two; the extra chunk (23,31) passes. Cosmetic.
- All three checksum files verify (28, 27 and 7 entries, all OK).

## Verdict
The result meets the pre-registered lead rule L(b) for k = 4 and PREREG items 1-5, with the three caveats above stated for the gate: the run5 gzip-hash wording of item 1, the missing label tags under item 4, and the fact that my own t = 5 re-run is a 2.2% sample while the full count rests on the folder's tables. It is not subsumed by anything in the folder's stated record (S_5 for a k-majority tournament was recorded only for k >= 45). Novelty is not judged here.

confirmed_scope: Given the folder's stored t = 5 tables (which record verify_k4.py passing 149,502,716 of 149,502,716 certificate lines over 949 chunks with every bound at most 987017/1000000, of which I re-ran 28 chunks holding 3,287,286 lines with 0 failures, alongside both enumerators, t = 3 and t = 4, and the S_4 check in full), PROOF.md proves that a non-explicit seven-voter 4-majority tournament (the lexicographic product of a generic 99/100-net in 7 coordinates with the 800-candidate profile extended by an order and its reverse) has property S_5, so F(4) >= 6 and, by appending order/reverse pairs, F(k) >= 6 for every k >= 4, which meets the lead rule L route (b) for the single named k = 4 and no F(3) rung of the ladder; novelty is judged separately.

pass: true
