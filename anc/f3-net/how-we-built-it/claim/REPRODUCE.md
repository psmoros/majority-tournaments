# REPRODUCE

Run every command from inside this folder (the folder that contains CLAIM.md), in a fresh shell, in the order
given. All paths are relative to this folder. Outputs that the commands create go to `work/`.

Requirements:
- `python3`: any CPython >= 3.8; steps 0, 1, 3 and 4 use the standard library only (fractions, json, itertools,
  math). No LP solver is used anywhere.
- Step 2 (first enumerator) needs a Python 3 with numpy (tested with numpy 2.0.2) and about 0.8 GB of memory. The
  command uses `${PYNP:-python3}`: if your `python3` has no numpy, set `PYNP` to an interpreter that has it, e.g.
  `export PYNP=/path/to/python`, before step 2 (the first command of step 2 fails at once if numpy is missing).
- A C compiler `cc` (tested with Apple clang) for steps 2 and 3.
- Run time on a loaded machine: step 1 about 20 s, step 2 about 10 s, step 3 about 10 s, step 4 under 1 s.

## Step 0. Working folder and file hashes

```sh
mkdir -p work
shasum -a 256 data/orbits4.txt data/certs4.json data/orbits4_c.txt data/extremal_config.txt
```

Expected (`sha256sum` gives the same values on systems without `shasum`):

```
ae5e53329d9943d2cf5a045a69a3585506744912345d939e16963570e233837b  data/orbits4.txt
0193f9c0abcc70d4aa3135c3b26dfeb4fd040168d6769c69f16f91e2c3e2b3dc  data/certs4.json
2d78276d64bb5eb6ce67d185585d558c03592d32ab31034d2f21d2466771e460  data/orbits4_c.txt
c39bf6664a1f8bf81b5a25da3bb22e0d1f84f549e24ab9971e67f7ebde80b38b  data/extremal_config.txt
```

## Step 1 (a). Verify all 4,095 certificates and the completeness of the orbit list (Python fractions only)

```sh
python3 -I check/verify_certs.py 4 data/orbits4.txt data/certs4.json --full
```

Expected output (timings in brackets vary):

```
(a) t=4: listed orbits 4095, Burnside 4095, multisets 98280, weights sum 7962624 (= 24^5 = 7962624: True), listed sizes sum 7962624, regenerated sizes match listed: True  [...]
(a, --full) looped over all 7962624 tuples; per-orbit counts equal listed sizes: True  [...]
(b) checked 4095 orbits  [...]
(c) t=4: orbits 4095; non-empty 2631 (tuples 5721000); empty 1464 (tuples 2241624); certificates valid 4095; exact LP value proved (primal point) 4095
    c* (max certified bound over non-empty orbits) = 225/236 ~ 0.9533898305; c* < 1: True; arg-max orbits: 75 (all exact value: True); first: 0123 0123 1230 3021 3210 size 1440 source False
    non-empty no-source: 448 orbits, tuples 991440, max bound 225/236 ~ 0.9533898305, arg-max orbits 75, first 0123 0123 1230 3021 3210
    non-empty with-source: 2183 orbits, tuples 4729560, max bound 15/16 ~ 0.9375000000, arg-max orbits 36, first 0123 0123 0231 3120 3210
    max bound over ALL closures (empty orbits included) = 225/236; arg-max orbits 75
    no non-empty no-source orbit has bound >= 1: True
RESULT t=4: ALL CHECKS PASSED  total time ...
```

The exit status is 0 iff every check passed. What each line checks: PROOF.md, Section 5.

## Step 2 (b). Rebuild the orbit list with the first enumerator and compare

```sh
${PYNP:-python3} -c "import numpy; print('numpy available:', numpy.__version__)"
${PYNP:-python3} check/enumerate_orbits.py 4 work/orbits4_py.txt
awk '!/^#/{print $1,$2,$3,$4,$5,$6}' data/orbits4.txt | cmp - work/orbits4_py.txt && echo "first enumerator: same representatives and sizes as data/orbits4.txt"
python3 -I check/compare_orbits.py work/orbits4_py.txt data/orbits4.txt
cc -O2 -o work/enum_uf check/enum_uf.c
./work/enum_uf 4 > work/uf_orbits4.txt
awk '!/^#/{print $1,$2,$3,$4,$5,$6}' data/orbits4.txt | cmp - work/uf_orbits4.txt && echo "union-find enumerator: same representatives and sizes as data/orbits4.txt"
```

Expected output:

```
numpy available: ...
t=4 m=24 tuples=7962624 orbits=4095 sum_sizes=7962624 orbit-stabiliser check OK, time ...s
first enumerator: same representatives and sizes as data/orbits4.txt
MINE : data/orbits4.txt: t=4, 4095 orbits, size sum 7962624
OTHER: work/orbits4_py.txt: t=4, 4095 orbits, size sum 7962624
expected size sum (t!)^5 = 7962624
orbits only in MINE: 0; only in OTHER: 0; common with different size: 0
RESULT: IDENTICAL (same orbit set, same sizes)
t=4 m=24 tuples=7962624 orbits=4095 sum_sizes=7962624
union-find enumerator: same representatives and sizes as data/orbits4.txt
```

(The `t=4 m=24 ... sum_sizes=7962624` line without "orbit-stabiliser" is printed by enum_uf on stderr.)

If the first line of this step fails (no numpy), stop: set PYNP (see Requirements) and rerun step 2 from its first
line; the later lines of the block keep running and the union-find line can hide the failure.

## Step 3 (c). Build and run the second (C) enumerator and compare its list with data/orbits4.txt

```sh
cc -O2 -o work/enum_orbits check/enum_orbits.c
./work/enum_orbits 4 work/orbits4_c.txt
python3 -I check/compare_orbits.py work/orbits4_c.txt data/orbits4.txt
cmp work/orbits4_c.txt data/orbits4_c.txt && echo "second enumerator: output byte-identical to data/orbits4_c.txt"
cc -O2 -o work/verify_complete check/verify_complete.c
./work/verify_complete 4 data/orbits4.txt
```

Expected output:

```
t=4 P=24 |G|=2880 tuples=7962624
orbits=4095 sum_of_orbit_sizes=7962624 (expected 7962624) OK
orbit-stabiliser check (size*|Stab|==|G| for every orbit): OK (failures=0)
orbit size histogram (size: number of orbits):
  24: 1
  120: 23
  240: 23
  480: 253
  720: 253
  1440: 1771
  2880: 1771
MINE : data/orbits4.txt: t=4, 4095 orbits, size sum 7962624
OTHER: work/orbits4_c.txt: t=4, 4095 orbits, size sum 7962624
expected size sum (t!)^5 = 7962624
orbits only in MINE: 0; only in OTHER: 0; common with different size: 0
RESULT: IDENTICAL (same orbit set, same sizes)
second enumerator: output byte-identical to data/orbits4_c.txt
t=4 tuples=7962624 listed orbits=4095 duplicates=0 sum of listed sizes=7962624
tuples whose canonical form is not listed: 0; listed lines never hit: 0; lines with hits != listed size: 0
RESULT: COMPLETE (every tuple maps to a listed orbit; all sizes match)
```

compare_orbits.py re-canonicalises every line of both files (so it would also accept a list written in another
labelling or coordinate order) and exits 0 iff the two orbit sets and sizes are identical. verify_complete
re-generates all 24^5 tuples in C, canonicalises each with string comparisons, and checks that every tuple's
canonical form is a listed line and that the hit counts equal the listed sizes.

## Step 4 (d). Evaluate V exactly at the extremal configuration (225/236 is attained)

```sh
python3 -I check/eval_V.py data/extremal_config.txt 225/236
python3 -I check/exact_config_check.py data/certs4.json
```

Expected output:

```
t = 4 points; all in the simplex (coordinates >= 0, sum 1): True
V (threshold form) = 225/236
V (3-set form)     = 225/236
no ties in any coordinate: True
order type (labels highest -> lowest per coordinate): 0123 0123 1230 3021 3210
canonical representative of its orbit: 0123 0123 1230 3021 3210
  point 0 beats [1, 2]
  point 1 beats [2, 3]
  point 2 beats [3]
  point 3 beats [0]
source (a point beating all others): none
V equals 225/236: True
orbit 0123 0123 1230 3021 3210 c = 225/236
  point 0: 75/236 75/236 17/236 13/59 17/236  sum 1
  point 1: 29/118 29/118 75/236 7/118 31/236  sum 1
  point 2: 11/59 11/59 61/236 35/236 13/59  sum 1
  point 3: 23/236 23/236 10/59 75/236 75/236  sum 1
V(p*) from the definition = 225/236 ; equals c: True
  point 0 beats [1, 2]
  point 1 beats [2, 3]
  point 2 beats [3]
  point 3 beats [0]
```

eval_V.py reads the four points from data/extremal_config.txt and computes V from the definition in two ways
(minimum over thresholds x_i in {0} U {p_{j,i}}, and minimum over all 10^4 choices of a 3-set of coordinates per
point); it does not read the certificate file. exact_config_check.py takes the exact optimal point stored with the
first arg-max orbit in data/certs4.json and evaluates V there from the definition (threshold form).

## File formats

- data/orbits4.txt: a comment line, then one line per orbit: the 5 order strings of the canonical representative
  (point labels 0..3 from the highest to the lowest coordinate value; strings sorted ascending; lexicographically
  smallest over the 24 relabellings), orbit size, realisable (1/0), source (1/0), a float LP value (informative
  only, never used in a decision), the exact certified bound c, exact value proved (1/0).
- data/orbits4_c.txt: the second enumerator's list: 5 order strings and the orbit size per line, same convention.
- data/certs4.json: {"t": 4, "convention": ..., "orbits": [...]}; per orbit: rep, size, source, realisable, c,
  lambda = [[r, weight], ...] (r_i = 0-based rank of the threshold point in string i; r_i = 4 means threshold 0,
  which covers no point), nu (4 values), mu (5 x 4 values; mu[i][q] multiplies g_{i,q} = p[s_i[q]][i] -
  p[s_i[q+1]][i] for q < 3 and g_{i,3} = p[s_i[3]][i]), primal (4 x 5 exact point in the closure attaining c), and
  either witness (4 x 5 strict rational point) or empty_cert (4 values). Rationals are JSON strings ("9/13").
- data/extremal_config.txt: four points, one per line, five rationals each.
