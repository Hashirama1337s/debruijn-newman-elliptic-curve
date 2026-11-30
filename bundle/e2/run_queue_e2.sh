#!/usr/bin/env bash
# BAR-E2 queue: NW workers pull pieces from pieces_e2.txt (mkdir locks in run/locks); each piece via run_e2.sh (resumable).
# Usage (from <LAB>/e2, evening only): bash run_queue_e2.sh <NW>
cd <LAB>/e2 || exit 1
NW=${1:-2}; mkdir -p run/locks
worker() {
  for n in $(cut -f1 pieces_e2.txt); do
    mkdir "run/locks/$n" 2>/dev/null || continue
    bash run_e2.sh run pieces_e2.txt "$n"; rc=$?
    echo "$(date +%H:%M:%S) worker $1 piece $n rc=$rc" >> run/queue.log
  done
}
for w in $(seq 1 $NW); do worker $w & done; wait
echo "$(date +%H:%M:%S) QUEUE DONE" >> run/queue.log
