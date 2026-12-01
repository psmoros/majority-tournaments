#!/bin/bash
# run1.sh "m1<TAB>m2<TAB>orbits<TAB>labelled<TAB>run<TAB>certifier command": regenerate one chunk's certificate stream
# and pipe it into mychk; nothing is stored. Appends one row to results.tsv.
cd "$(dirname "$0")"
IFS=$'\t' read -r m1 m2 orb lab run cmd <<< "$1"
set -o pipefail
t0=$(date +%s)
out=$(./enum7 5 1 $m1 $((m1+1)) - 1 $m2 $((m2+1)) 2>/dev/null | $cmd 3>&1 >/dev/null 2>/dev/null | ./mychk $m1 $m2 2>&1)
rc=$?
lines=$(sed -n 's/.*lines=\([0-9]*\).*/\1/p' <<< "$out"); sum=$(sed -n 's/.*size_sum=\([0-9]*\).*/\1/p' <<< "$out")
mb=$(sed -n 's/.*max_bound=\([0-9\/]*\).*/\1/p' <<< "$out")
st=FAIL
if [ $rc -eq 0 ] && [[ "$out" == *PASS ]] && [ "$lines" = "$orb" ] && [ "$sum" = "$lab" ]; then st=PASS; fi
printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%ss\n' $m1 $m2 "${lines:--}" "${sum:--}" "${mb:--}" $orb $lab $run $st $(( $(date +%s) - t0 )) >> results.tsv
[ $st = PASS ] || printf '%s %s rc=%s %s\n' $m1 $m2 $rc "$(head -c 300 <<< "$out")" >> failures.log
