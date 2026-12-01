# RECEIPTS: real output of sh verify-it-yourself/run_checks.sh, run from this package folder

Run on the contributor's machine (macOS, Apple clang, Python 3.14), from a fresh copy of the package, at load about 5; finished 2026-11-30T18:27Z (file time of the saved output). Wall time of the whole script: 6.7 s (/usr/bin/time). Output, verbatim:

```
sha256 ok: object/orbits4.txt
sha256 ok: object/extremal_config.txt
sha256 ok: object/certs4.json.gz
== completeness: complete4 object/orbits4.txt (all 24^5 order types) ==
listed orbits: 4095 (expected 4095)
sum of listed orbit sizes: 7962624 (expected 24^5 = 7962624)
malformed lines: 0; non-canonical lines: 0; repeated orbits: 0
tuples generated: 7962624
tuples whose orbit is not listed: 0
listed orbits never hit: 0; listed orbits whose hit count differs from the listed size: 0
COMPLETE: yes
complete4 exit status: 0, wall time: 1 s
== certificates: check_certs.py (exact, fractions only) ==
orbit list: 4095 orbits, listed sizes sum 7962624
decompressed certificate file: 3046568 bytes, sha256 0193f9c0abcc70d4aa3135c3b26dfeb4fd040168d6769c69f16f91e2c3e2b3dc
certificate file: 4095 orbit certificates
certificates valid: 4095 of 4095 listed orbits; exact value proved by a closure point: 4095
non-empty orbits: 2631 (tuples 5721000); empty orbits: 1464
max certified bound over all orbits (4095 orbits, 7962624 tuples): 225/236; arg-max orbits 75; first 0123 0123 1230 3021 3210
max certified bound over nonempty orbits (2631 orbits, 5721000 tuples): 225/236; arg-max orbits 75; first 0123 0123 1230 3021 3210
max certified bound over ne_nosource orbits (448 orbits, 991440 tuples): 225/236; arg-max orbits 75; first 0123 0123 1230 3021 3210
max certified bound over ne_source orbits (2183 orbits, 4729560 tuples): 15/16; arg-max orbits 36; first 0123 0123 0231 3120 3210
c* (max over all 4095 orbits) = 225/236; c* < 1: True
extremal configuration: in the simplex True; ties False; V (threshold form) = 225/236; V (3-set form) = 225/236
extremal configuration: order type 0123 0123 1230 3021 3210; canonical 0123 0123 1230 3021 3210
problems: 0
CERTIFICATES: all valid
check_certs.py exit status: 0, wall time: 2 s
all checks passed: hashes; 4095 orbits complete over all 7962624 types; 4095 exact certificates, max bound 225/236 < 1; total wall time 6 s
PASS
```
