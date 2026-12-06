#!/bin/sh
# Runs every computation of the first programs (RUN_IT_YOURSELF.md lists the same commands one by one).
# Usage, from the folder f8-lower:  sh check/run_all.sh PY     (PY = a Python 3 with numpy and scipy)
# Writes out/; at most three processes at a time; compares key lines with check/expected/.
PY="$1"; mkdir -p out
job1() { "$PY" -I -B check/fp6tl_th.py 0 1 out/out_fp6tl_th34.txt 3/4; }
job2() { "$PY" -I -B check/fpN.py 6 2,1,1,1,1 3/4 out/out_fpN_6_2_1_1_1_1_th34.txt; }
job3() {
  "$PY" -I -B check/cfail.py 4 43 25 2000 > out/out_cfail_4_43_25.txt
  "$PY" -I -B check/cfail.py 4 17 10 2000 > out/out_cfail_4_17_10.txt
  "$PY" -I -B check/cfail.py 4 27 16 2000 > out/out_cfail_4_27_16.txt
  for B in 1,1,1,1,1 2,1,1,1 2,2,1 3,1,1 3,2 4,1 5; do
    "$PY" -I -B check/fpN.py 5 $B 3/4 out/out_fpN_5_$(echo $B | tr , _)_th34.txt; done
  for B in 2,2,1,1 2,2,2 3,1,1,1 3,2,1 4,1,1 3,3 4,2 5,1 6; do
    "$PY" -I -B check/fpN.py 6 $B 3/4 out/out_fpN_6_$(echo $B | tr , _)_th34.txt; done
  "$PY" -I -B check/fpN.py 5 1,1,1,1,1 59/100 out/out_fpN_ctrl_5_1_1_1_1_1_th59_100.txt
  "$PY" -I -B check/fpN.py 5 1,1,1,1,1 7/12 out/out_fpN_ctrl_5_1_1_1_1_1_th7_12.txt
  "$PY" -I -B check/fp6tl_th.py 172 174 out/out_fp6tl_ctrl_th13_20.txt 13/20
  "$PY" -I -B check/lowobj.py > out/out_lowobj.txt
  "$PY" -I -B check/orbitcheck.py > out/out_orbitcheck.txt
  "$PY" -I -B check/frrand_s.py 8 1000 8 > out/out_frrand_k8.txt
}
job1 & job2 & job3; wait
for f in out/out_fp*.txt; do
  k=out/key_$(basename "$f" .txt | sed 's/^out_//').txt
  { grep '^DONE' "$f" | sed -E 's/ least margin.*$//'; echo "BAD_or_UNVERIFIED_lines $(grep -cE '^(BAD|UNVERIFIED)' "$f")"; } > "$k"
done
for e in check/expected/*.txt; do
  b=$(basename "$e")
  if cmp -s "$e" "out/$b"; then echo "MATCH $b"; else echo "DIFFER $b"; fi
done
echo "run_all finished"
