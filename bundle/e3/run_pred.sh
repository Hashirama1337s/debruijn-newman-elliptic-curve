#!/usr/bin/env bash
cd <LAB-WSL>/e3
run() { timeout 600 $HOME/mamba/envs/pari/bin/gp -q pred_e3v2_$1.gp < /dev/null > pred_e3v2_$1_stdout.txt 2>&1; echo "exit $?" >> pred_e3v2_$1_stdout.txt; }
run 1 & run 2 & wait; run 3 & run 4 & wait; run 5 & run 6 & wait; run 7
