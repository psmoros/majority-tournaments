# RECEIPTS: real output of sh verify-it-yourself/run_checks.sh, run from a fresh copy of this package folder

Run finished at 2026-12-01T02:05:24Z (date -u), on the contributor's machine (macOS, Apple clang 17.0.0, Python 3.14.2 standard library).
Wall time of the whole script: 18.74 s (/usr/bin/time -p: real 18.74, user 18.41, sys 0.17). Exit status 0. Output, verbatim (the script prints no temporary paths):

```
[1] object files
files in object/: 30 (expected 30)
object sha256: 30 of 30 match, 0 mismatched or missing
[2] reassemble and decompress the t = 4 certificates
cert_t4.txt sha256 3e5b4794163ae30ccb15b2172493bf7adbf2f840d9ed1384d8af5d1d1f91c12f (expected 3e5b4794163ae30ccb15b2172493bf7adbf2f840d9ed1384d8af5d1d1f91c12f)
[3] t = 3 and t = 4 certificates (exact arithmetic, completeness)
t=3 file=cert_t3.txt bound C=99/100; labelled no-source 7-tuples N_3 = 21,000 (DP of this program)
lines 7; distinct tuples 7; stated sizes sum 21,000; required N_3 = 21,000
largest certificate bound 171429/200000 (<= 99/100 required)
defects: F=0 N=0 A=0 W=0 T=0 B=0 K=0 S=0
complete list (distinct canonical no-source representatives, sizes sum to N_3): True
PASS
t=4 file=cert_t4.txt bound C=99/100; labelled no-source 7-tuples N_4 = 688,128,000 (DP of this program)
lines 11800; distinct tuples 11800; stated sizes sum 688,128,000; required N_4 = 688,128,000
largest certificate bound 912133/1000000 (<= 99/100 required)
defects: F=0 N=0 A=0 W=0 T=0 B=0 K=0 S=0
complete list (distinct canonical no-source representatives, sizes sum to N_4): True
PASS
[4] S_4 of object/orders_n800.txt and P5 = P7
orders 5, candidates 800, every order a permutation: yes
P5 = P7: pairs 319600, mismatches 0
S_4: 4-sets examined 16938959800 (C(800,4) = 16938959800), 4-sets without a common beater 0
PASS
[5] t = 5 result tables against the census ledgers
N_5 (DP of certcheck.py) = 77,158,029,312,000
ledgers: run5 non-empty chunks 151 (expected 151), run6 798 (expected 798), together 949
ledgers: orbit total 149,502,716 (expected 149,502,716); labelled total 77,158,029,312,000 (N_5 77,158,029,312,000)
canon: rows 949; chunks required 949; covered 949; missing 0
pyv: rows 798; chunks required 798; covered 798; missing 0
join: rows 798; chunks required 798; covered 798; missing 0
r5verify: rows 151; chunks required 151; covered 151; missing 0
r5regen: rows 151; chunks required 151; covered 151; missing 0
canon: lines 149,502,716, size sum 77,158,029,312,000; verified certificate lines (pyv + r5verify) 149,502,716; largest certificate bound 987017/1000000
enum: enum7 chunks 949, indep chunks 949; chunks where they differ 0; non-empty chunks where enum7 != ledgers 0
enum: totals_indep.txt t = 5: (149502716, 77158029312000)
problems: 0
PASS
wall time: 19 s
all checks passed: object hashes; cert_t4 reassembled; t = 3 (7 lines) and t = 4 (11,800 lines) certificates and completeness; S_4 of the profile on all 16,938,959,800 4-sets; P5 = P7; t = 5 tables consistent with the ledgers
PASS
```
