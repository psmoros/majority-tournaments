# How the object was built

Everything here is copied byte for byte from the run folders named below (sha256 in ../SHA256SUMS; the claim's own
table of authors and hashes is claim/check/SOURCES.txt).

- claim/: CLAIM.md, PROOF.md and REPRODUCE.md of the claim (run 2026-11-30-0811), its checks claim/check/ and the
  second enumerator's orbit list claim/data/orbits4_c.txt. To run claim/REPRODUCE.md verbatim, first put the
  object files where it expects them, from this folder:

      cd claim && mkdir -p data && cp ../../object/orbits4.txt ../../object/extremal_config.txt data/
      gunzip -c ../../object/certs4.json.gz > data/certs4.json

  then follow claim/REPRODUCE.md from inside claim/ (step 2 needs a Python with numpy).
- lp/lp_certs.py and lp/assemble.py: the LP stage that produced the certificates (lens enum-py of run 2026-11-30-0811;
  run there with Python 3.13.2, numpy 2.5.4, scipy 1.18.1). For each orbit of a raw orbit list from
  claim/check/enumerate_orbits.py it solves a float LP with HiGHS, rebuilds the dual solution in exact rational
  arithmetic and checks it; assemble.py merges the per-worker files into the orbit list and certs4.json:

      python3 claim/check/enumerate_orbits.py 4 orbits4_raw.txt      # needs numpy
      for w in 0 1 2; do python3 lp/lp_certs.py 4 orbits4_raw.txt certs4_w$w.jsonl $w 3; done
      mkdir -p out && python3 lp/assemble.py 4 orbits4_raw.txt 'certs4_w*.jsonl' out

  (Python with numpy and scipy, run from this folder. Another HiGHS version may choose other optimal vertices,
  hence other certificates; the exact bounds must not change.) The certificates do not depend on how they were
  found: verify-it-yourself/ checks them exactly.
- PREREG_run-2026-11-30-0811.md: the pre-registration frozen before the computation; PREREG_folder-2026-11-30-1814.md:
  the same criterion, frozen again for the folder whose panel reviewed this package.
