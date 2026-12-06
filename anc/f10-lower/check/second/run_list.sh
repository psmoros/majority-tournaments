#!/bin/bash
# run_list.sh THP THQ NX CERTSAMPLE W WID CAPSEC STRUCT...   (run from a folder holding ./fp7; bash, not zsh)
# Runs ./fp7 (orderly mode) on each block structure in turn, worker WID of W, each call under a perl alarm cap.
THP=$1; THQ=$2; NX=$3; CS=$4; W=$5; WID=$6; CAP=$7; shift 7
for s in "$@"; do
  tag=$(echo "$s" | tr -d ,)
  N=$(echo "$s" | tr ',' '\n' | awk '{t+=$1} END{print t}')
  o=out/out_N${N}_${tag}_th${THP}_${THQ}_w${WID}of${W}.txt
  c=cert/cert_N${N}_${tag}_th${THP}_${THQ}_w${WID}of${W}.txt
  nice -n 10 perl -e 'alarm shift; exec @ARGV' "$CAP" ./fp7 "$s" "$THP" "$THQ" "$NX" ord "$o" "$c" "$W" "$WID" "$CS"
  echo "rc=$? $(date -u +%H:%M:%S) $(tail -1 "$o" | cut -c1-200)"
done
