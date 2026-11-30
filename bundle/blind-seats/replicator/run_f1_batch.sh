#!/bin/bash
# Sequential F1 runs inside WSL, each under its own timeout; ulimit caps address space at 8 GB.
# Launched from Windows as: memcap.py 8 wsl -d Ubuntu -- bash run_f1_batch.sh <batchname>
ulimit -v 8388608
cd <SEATS-WSL>/ec-dbn-blind
run() { echo "== $1 $(date +%T)"; timeout 590 python3 f1_gauss.py "$@" > /dev/null 2>"runs/err_$(basename "$1" .json).txt"; echo "exit $? $(date +%T)"; }
case "$1" in
  main)
    run runs/f1_t38_100_374.json 100 374/1000 19/50 16 1/20 60 0
    run runs/f1_t42_100_374.json 100 374/1000 21/50 16 1/20 60 0
    run runs/f1_t38_800_5.json 800 1/2 19/50 16 1/20 60 1
    run runs/f1_t38_3000_374.json 3000 374/1000 19/50 16 1/20 60 1
    run runs/f1_t38_6000_49.json 6000 49/100 19/50 16 1/20 60 1
    run runs/f1_t38_9000_5.json 9000 1/2 19/50 16 1/20 60 1
    ;;
  prec80)
    run runs/f1p80_t38_10_2.json 10 1/5 19/50 16 1/10 80 0
    run runs/f1p80_t38_100_374.json 100 374/1000 19/50 16 1/10 80 0
    run runs/f1p80_t42_100_374.json 100 374/1000 21/50 16 1/10 80 0
    run runs/f1p80_t38_800_5.json 800 1/2 19/50 16 1/10 80 1
    run runs/f1p80_t38_3000_374.json 3000 374/1000 19/50 16 1/10 80 1
    run runs/f1p80_t38_6000_49.json 6000 49/100 19/50 16 1/10 80 1
    run runs/f1p80_t38_9000_374.json 9000 374/1000 19/50 16 1/10 80 1
    run runs/f1p80_t38_9000_5.json 9000 1/2 19/50 16 1/10 80 1
    ;;
esac
echo BATCH_DONE
