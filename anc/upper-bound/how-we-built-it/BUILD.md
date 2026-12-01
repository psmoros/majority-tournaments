# How the proof was tested in the claim folder

- CLAIM.md and REPRODUCE.md: the claim's own statement and test commands, copied verbatim. REPRODUCE.md is written
  for the claim folder; run its commands from this how-we-built-it/ folder (its step 1 starts with `cd check`),
  where check/ holds the same four programs under the same names. Step 0 (shasum -c SHA256SUMS.txt) is not
  reproducible here: the claim's SHA256SUMS.txt also lists third-party texts (the papers of Fidler 2011, ABKKW 2006,
  Ai-Yi and Charikar-Ramakrishnan-Wang, and two saved status pages) that are not shipped in this package; those
  texts are only cited (README.md, Credits; the-record-we-beat/record.md).
- check/thmB_exec.c (C): executes Theorem B's proof as an algorithm on every (2,3)-, (2,4)- and (3,4)-ABMT with
  |V| <= 5 (multisets and ordered tuples of lists), with the negative controls a-1 and b-1 (REPRODUCE.md steps 2-3).
- check/coro_check.py (Python 3, standard library): the corollary's 2-product reduction, every allowed set projected
  (REPRODUCE.md step 4).
- check/coro_indep.py (Python 3, standard library): a second program for the reduction, written by a different
  session of the same run (REPRODUCE.md step 4b). Its separate authorship is attested by the run's records and was
  not verified by the review panel (see panel/gate.md).
- check/binom_table.py: C(2k-1,k) against a recomputation of Fidler's Table 1 (REPRODUCE.md step 5).
- PREREG_run-2026-12-01-0102.md: the repair folder's pre-registration, an unchanged copy of the rule frozen in the
  sibling folder 2026-11-30-2354 before the claim was checked.
- Paths inside CLAIM.md, REPRODUCE.md and object/PROOF.md (papers/, check/, status/) refer to the claim folder they
  were written in.
- No search produced the proof; it is a written argument (object/PROOF.md). No null test is needed (no statistic is
  compared with chance). The standalone checker in verify-it-yourself/ was written for this package and shares no
  code with these programs.
