#!/usr/bin/env bash
# continuation of run_pred3.sh (its loop was stopped after round 4 to run the remaining pieces in parallel; 12 cores)
cd <LAB-WSL>/e3
run() { timeout 600 $HOME/mamba/envs/pari/bin/gp -q pred_e3v3_$1.gp < /dev/null > pred_e3v3_$1_stdout.txt 2>&1; echo "exit $?" >> pred_e3v3_$1_stdout.txt; }
for p in 9 10 11 12 13 14 15; do run $p & done; wait
echo ALLDONE > run_pred3.done
