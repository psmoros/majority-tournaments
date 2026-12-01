#!/bin/bash
# runall.sh [workers]: run every chunk of chunks.tsv not yet PASS in results.tsv; resumable.
cd "$(dirname "$0")"; touch results.tsv
awk -F'\t' 'NR==FNR{ if($9=="PASS") d[$1" "$2]=1; next } !(($1" "$2) in d)' results.tsv chunks.tsv > todo.tsv
echo "todo $(wc -l < todo.tsv) chunks, start $(date)"
tr '\n' '\0' < todo.tsv | xargs -0 -n 1 -P ${1:-3} nice -n 15 ./run1.sh
echo "finished $(date)"
