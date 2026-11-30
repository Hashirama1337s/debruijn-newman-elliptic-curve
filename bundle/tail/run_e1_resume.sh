#!/usr/bin/env bash
# Resume the BAR-E1 sweep after an interruption: clear locks of segments without a .done.json, then rerun the driver
# (finished segments are skipped by their done files' locks; unfinished ones resume from their checkpoints).
cd <LAB>/tail || exit 1
for i in $(seq -w 1 11); do [ -f e1/seg_$i.done.json ] || rmdir e1/lock_$i 2>/dev/null; done
bash run_e1_sweep.sh
