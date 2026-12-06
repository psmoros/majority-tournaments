#!/bin/sh
# run_fp.sh THP THQ NLIST  -- enumerate (fpenum), certify (certify.py), verify (verify.py) every block structure
# of N items for each N in NLIST at theta = THP/THQ.  Run from a folder holding fpenum.c, certify.py, verify.py (see RUN_IT_YOURSELF.md).  Stdlib python3 and cc only.
# Writes out/inst_*, cert/cert_*, and prints one line per program and structure.
set -e
THP=$1; THQ=$2; shift 2
[ -x ./fpenum ] || cc -O2 -o fpenum fpenum.c
mkdir -p out cert
for N in "$@"; do
  if [ "$N" = 5 ]; then L="1,1,1,1,1 2,1,1,1 2,2,1 3,1,1 3,2 4,1 5"; fi
  if [ "$N" = 6 ]; then L="1,1,1,1,1,1 2,1,1,1,1 2,2,1,1 2,2,2 3,1,1,1 3,2,1 3,3 4,1,1 4,2 5,1 6"; fi
  for s in $L; do
    tag=$(echo "$s" | tr -d ,)
    inst=out/inst_N${N}_${tag}_th${THP}_${THQ}.txt
    cert=cert/cert_N${N}_${tag}_th${THP}_${THQ}.txt
    ./fpenum "$s" "$THP" "$THQ" "$inst"
    "${PY:-python3}" -I -B certify.py "$s" "$THP" "$THQ" "$inst" "$cert"
    "${PY:-python3}" -I -B verify.py "$s" "$THP" "$THQ" "$inst" "$cert"
  done
done
