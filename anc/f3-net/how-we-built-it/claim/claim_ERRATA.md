# Errata for claim/ of run folder 2026-11-30-1814 (claim/ itself is never edited after its panel)

Recorded by the run's lead session from the panel (REPRODUCE notes N1-N3, CRITERION's wording slips). None changes a
value, object or proof step.
- N1. CLAIM.md (Files: "No LP solver is used by any check") and REPRODUCE.md (Requirements: "No LP solver is used
  anywhere") are literally contradicted by the supplementary check/d3_numeric.py (HiGHS via scipy), added in this
  folder for the D3 paragraph. Read: "No LP solver is used by any check that the proof or REPRODUCE.md uses".
- N2. The D3 paragraph of CLAIM.md has no expected-output block in REPRODUCE.md. The REPRODUCE skeptic ran it by hand
  and also certified the D3 maximum 9/10 exactly with rational dual certificates for all 42 orbits (its own code,
  outside claim/).
- N3. CORRECTIONS.md calls its edits "text only" although item 3 adds the file check/d3_numeric.py, and speaks of
  "twelve check-file hashes" where the twelve rows are eight check files and four data files (a thirteenth row was
  added for d3_numeric.py).
- CRITERION's condition: F(3) >= 5 is one result with two proofs in this workspace (folder 2026-11-30-1714's explicit
  profile and this computer-assisted proof); it is never reported as two separate bounds.
