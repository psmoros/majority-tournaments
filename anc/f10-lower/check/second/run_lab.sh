#!/bin/bash
# run_lab.sh THP THQ NX CAPSEC STRUCT...  -- labelled mode (no symmetry pruning) cross-check, no certificate file
THP=$1; THQ=$2; NX=$3; CAP=$4; shift 4
for s in "$@"; do
  tag=$(echo "$s" | tr -d ,)
  N=$(echo "$s" | tr ',' '\n' | awk '{t+=$1} END{print t}')
  o=out/lab_N${N}_${tag}_th${THP}_${THQ}.txt
  nice -n 10 perl -e 'alarm shift; exec @ARGV' "$CAP" ./fp7 "$s" "$THP" "$THQ" "$NX" lab "$o" - 1 0
  echo "rc=$? $(date -u +%H:%M:%S) $(tail -1 "$o")"
done
