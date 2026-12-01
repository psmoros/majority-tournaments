# How the object was built and checked in the claim folder

- CLAIM.md and REPRODUCE.md: the claim's own statement and commands, copied verbatim. REPRODUCE.md is written for the
  claim folder layout (object/, check/ next to it, object/cert_t4.txt uncompressed); RUN_IT_YOURSELF.md section 2
  rebuilds that layout from this package. REPRODUCE.md step 0 checks the claim's SHA256SUMS.txt files, which are not
  copied here: the object sha256 values are in verify-it-yourself/run_checks.sh, and the decompressed cert_t4.txt has
  the claim's sha256 3e5b4794163ae30ccb15b2172493bf7adbf2f840d9ed1384d8af5d1d1f91c12f.
- check/ (all of the claim's check/, with its SHA256SUMS.txt): enum7.c (t = 5 representatives, chunk by chunk;
  deterministic), cert5w.c, cert5w2.c, cert5r.c, cert5.c (the certifiers that wrote the t = 5 certificates; floating
  point only to find them), verify_k4.py (exact checker of Lemma 2.1, Python standard library), canon_all.py
  (canonicity, orbit sizes, keys), joinall.py, run5regen.py, run5verify.py, pyverify_all.py, t13_run5_verify.py (the
  per-chunk S2-S5 loops of PROOF.md Section 3.3), final_check.py (the table check), t2_counts.py, t1_constants.py,
  t7_ledger_check.py, enum_indep/ (the second, independently written enumerator with Burnside counts), s4check.c,
  chk5.c, chkdef.c, rchk2.c, t10_p5p7.py (S_4 of the profile and P5 = P7), hashsum7.c, gen.py.
- PREREG_run-2026-11-30-2246.md: the run folder's pre-registration (lead F(4) >= 6, route L(b)), frozen at
  2026-11-30T22:55:49Z before any lens of that folder computed.
- The object came from computation plus a written argument: the census (run 2026-11-30-1805) and its repair and audit
  (run 2026-11-30-2246); the proof (object/PROOF.md) was written and re-derived line by line in run 2026-11-30-2246.
  No statistic is compared with chance, so no null test applies.
- The checkers in verify-it-yourself/ (certcheck.py, s4_check.c, tables_check.py) were written for this package from
  the definitions in PROOF.md and share no code with check/ (tables_check.py follows the column layout that
  PROOF.md Section 3.3 documents).
