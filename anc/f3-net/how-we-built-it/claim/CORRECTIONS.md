# CORRECTIONS: this claim/ is runs/2026-11-30-0811/claim/ re-assembled in folder 2026-11-30-1814, with these edits

All edits are text only (no data file, certificate or checker program changed; the four data hashes of REPRODUCE.md
step 0 and the twelve check-file hashes of check/SOURCES.txt are unchanged). They come from the fresh re-verification
by this folder's lens repro-fresh (items T1-T6 of its report), applied by the run's lead at 2026-11-30T19:2xZ.
1. T1, PROOF.md (end of section 3, the size remark): the construction has C(112,5) - C(107,5) = 27,845,146 distinct
   points, not C(112,5) = 134,153,712 (y and y + (1/N)(1,1,1,1,1) give the same point); the remark now says so.
   CLAIM.md "Rung claimed": "about 1.3e8 points" -> "about 2.8e7 points". No logical effect.
2. T2, check/SOURCES.txt: the sentence "All copied files are byte-identical ... no edits at all" contradicted the row
   saying check/verify_certs.py was edited once by the lead; it now says so.
3. T3, CLAIM.md: new section "D3", because PREREG's Statistic line asks for the D3 maximum to be reported (route R1
   does not use it); new file check/d3_numeric.py (NUMERICAL) and its row in check/SOURCES.txt.
4. T4, PROOF.md section 2: a paragraph "LP formulation" after Lemma 2.1 displays the LP and its dual (PREREG
   threshold 5 asks for the LP formulation in full).
5. T5, PROOF.md Lemma 1.4: added that K_S is non-empty (it contains the point with every coordinate 1/5).
6. T6, REPRODUCE.md step 2: a note to stop and set PYNP if the numpy line fails.
Also removed: the work/ folder that an earlier REPRODUCE run had left in the copy (it is re-created by step 0).
7. status/STATUS.md: a note that the same workspace holds an unpublished explicit-profile proof of the same
   inequality (disclosure for the panel; it is not published prior art).
