#!/bin/bash
# Driver of the first program: relative paths, explicit structure list, one binary per structure under a perl
# alarm (1800 s) at nice -n 10. Run from the folder f10-lower after check/build.sh.
# Usage: check/run_fp.sh OUTDIR p q minw N TAG size1 [size2 ...]   (theta = p/q; t = 7 always; N items, 7 - N extra rows)
# Writes OUTDIR/TAG_N<N>_prog_<sizes>.txt (progress + DONE line) and appends failures to OUTDIR/TAG_bad.txt.
# Prints one line per structure: "N=<N> <sizes> <DONE line>".
OUT=$1; P=$2; Q=$3; MINW=$4; NN=$5; TAG=$6; shift 6
mkdir -p "$OUT"; touch "$OUT/${TAG}_bad.txt"
for sz in "$@"; do
  pf="$OUT/${TAG}_N${NN}_prog_${sz}.txt"
  rm -f "$pf"
  nice -n 10 perl -e 'alarm shift; exec @ARGV' 1800 check/bin/fp${NN}xc "$P" "$Q" "$MINW" 0 -1 "$OUT/${TAG}_bad.txt" "$pf" "$sz" 7
  echo "N=$NN $sz $(grep DONE "$pf" | tail -1)"
done
