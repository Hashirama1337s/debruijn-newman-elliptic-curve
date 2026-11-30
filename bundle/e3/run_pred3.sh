#!/usr/bin/env bash
cd <LAB-WSL>/e3
run() { timeout 600 $HOME/mamba/envs/pari/bin/gp -q pred_e3v3_$1.gp < /dev/null > pred_e3v3_$1_stdout.txt 2>&1; echo "exit $?" >> pred_e3v3_$1_stdout.txt; }
for a in 1 3 5 7 9 11 13; do b=$((a+1)); run $a & run $b & wait; done; run 15
echo ALLDONE > run_pred3.done
