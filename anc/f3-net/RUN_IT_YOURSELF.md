# Run it yourself (fresh shell, from this folder; needs sh, a C compiler cc, Python 3 >= 3.9, and shasum or sha256sum)

    sh verify-it-yourself/run_checks.sh

Expected output: the lines in verify-it-yourself/RECEIPTS.md (wall times vary), ending with

    c* (max over all 4095 orbits) = 225/236; c* < 1: True
    ...
    CERTIFICATES: all valid
    ...
    PASS

## What the object is
- object/orbits4.txt: one line per orbit of the 24^5 = 7,962,624 order types of four labelled points in five
  coordinates, under relabelling points (S_4) and coordinates (S_5): the 5 order strings of the canonical
  representative (labels 0..3 from the highest to the lowest coordinate value; strings sorted ascending;
  lexicographically smallest over the 24 relabellings), orbit size, realisable (1/0), source (1/0), a float LP value
  (informative only, never used by any check), the exact certified bound c, exact value proved (1/0).
- object/certs4.json.gz: gzip (-9 -n) of certs4.json, sha256 of the decompressed file
  0193f9c0abcc70d4aa3135c3b26dfeb4fd040168d6769c69f16f91e2c3e2b3dc (3,046,568 bytes). To get the file itself:
  `gunzip -c object/certs4.json.gz > certs4.json`. Per orbit: rep, size, source, realisable, c, lambda (pieces r with
  weights), nu (4 values), mu (5 x 4 values), primal (a closure point attaining c), and witness (a strict point) or
  empty_cert. Rationals are JSON strings such as "9/13". The field convention is stated inside the file.
- object/extremal_config.txt: four points of the simplex (exact rationals) in general position with V = 225/236.

## What the checkers verify
verify-it-yourself/complete4.c (C): every listed line is a valid canonical representative, no orbit is listed twice,
there are 4,095 lines and the sizes sum to 7,962,624; then it generates all 7,962,624 order types, canonicalises each
(24 relabellings, sort the 5 strings, lexicographic minimum) and checks that each one's orbit is listed and that the
number of types hitting each line equals its listed size.

verify-it-yourself/check_certs.py (Python fractions): for each of the 4,095 orbits, with the type S read from the
representative, closure constraints g_{i,q}(p) = p[S_i[q]][i] - p[S_i[q+1]][i] (q = 0,1,2) and
g_{i,3}(p) = p[S_i[3]][i], pieces r (r_i in 0..4; point j covered in coordinate i iff r_i < 4 and its rank in S_i is
at least r_i; L_r(p) = sum over r_i < 4 of p[S_i[r_i]][i]): every piece covers every point in at least 3
coordinates, lambda >= 0 with sum 1, mu >= 0, and the identity
c - sum_k lambda_k L_{r^k}(p) = sum_{i,q} mu_{i,q} g_{i,q}(p) + sum_j nu_j (1 - sum_i p_{j,i}) holds coefficient by
coefficient (21 equalities). This proves V <= c on the closed type (how-we-built-it/claim/PROOF.md, Lemmas 1.3 and
2.1). It also checks the strict witness or the emptiness certificate, that the closure point attains c (V computed
from the definition), that all flags and bounds agree with object/orbits4.txt, that every bound is < 1 (maximum
225/236), and that V at object/extremal_config.txt is 225/236 (computed twice from the definition).

## Rebuild the object
how-we-built-it/BUILD.md gives the commands (the enumerators are standard-library Python or C; the LP stage needs
numpy and scipy). The claim folder's own reproduction steps are in how-we-built-it/claim/REPRODUCE.md.
