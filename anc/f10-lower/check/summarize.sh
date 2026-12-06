#!/bin/bash
# Summary of the DONE lines written by check/run_fp.sh, in a fixed structure order,
# with the machine-dependent "elapsed" field removed, plus per-N totals. Missing DONE lines print "MISSING".
# Usage: check/summarize.sh OUTDIR TAG N1 [N2 ...]
OUT=$1; TAG=$2; shift 2
P5="5 4,1 3,2 3,1,1 2,2,1 2,1,1,1 1,1,1,1,1"
P6="6 5,1 4,2 4,1,1 3,3 3,2,1 3,1,1,1 2,2,2 2,2,1,1 2,1,1,1,1 1,1,1,1,1,1"
P7="7 6,1 5,2 5,1,1 4,3 4,2,1 4,1,1,1 3,3,1 3,2,2 3,2,1,1 3,1,1,1,1 2,2,2,1 2,2,1,1,1 2,1,1,1,1,1 1,1,1,1,1,1,1"
for n in "$@"; do
  case $n in 5) PL=$P5;; 6) PL=$P6;; 7) PL=$P7;; *) echo "bad N"; exit 1;; esac
  for sz in $PL; do
    pf="$OUT/${TAG}_N${n}_prog_${sz}.txt"
    d=$(grep DONE "$pf" 2>/dev/null | tail -1 | sed 's/ elapsed.*//')
    [ -z "$d" ] && d="MISSING"
    echo "N=$n $sz $d"
  done | awk -v n=$n '{print} / DONE /{ns++; for(i=1;i<=NF;i++){ if($i=="matrices")m+=$(i+1); if($i=="pairs")p+=$(i+1); if($i=="valid")v+=$(i+1); if($i=="cert")c+=$(i+1); if($i=="allcert")a+=$(i+1); if($i=="unres")u+=$(i+1); if($i=="failcand")f+=$(i+1); if($i=="extrachecks")x+=$(i+1)} } /MISSING/{miss++} END{printf "TOTAL N=%d structures_done %d missing %d matrices %d pairs %d valid %d cert %d allcert %d extrachecks %d unres %d failcand %d\n", n, ns, miss+0, m, p, v, c, a, x, u, f}'
done
