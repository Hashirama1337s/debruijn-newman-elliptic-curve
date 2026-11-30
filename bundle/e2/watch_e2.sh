#!/usr/bin/env bash
# BAR-E2 watcher (for a Monitor tool): prints one line per event: piece finished/failed, error lines, stall (no checkpoint growth
# for 20 minutes while the queue is not done), and a heartbeat every 30 minutes with points done. Exits when QUEUE DONE.
cd <LAB>/e2/run || exit 1
last_beat=$(date +%s); last_size=0; last_change=$(date +%s)
touch queue.log; seen=0
while true; do
  n=$(wc -l < queue.log)
  if [ "$n" -gt "$seen" ]; then sed -n "$((seen+1)),${n}p" queue.log; seen=$n; fi
  touch .errors_seen
  grep -l "Traceback\|cannot certify\|ratio enclosure too wide\|MemoryError" e2_*.log 2>/dev/null | while read f; do
    grep -qx "$f" .errors_seen || { echo "ERROR in $f"; echo "$f" >> .errors_seen; }
  done
  size=$(cat e2_*.ckpt.jsonl 2>/dev/null | wc -l)
  now=$(date +%s)
  if [ "$size" -ne "$last_size" ]; then last_size=$size; last_change=$now; fi
  if [ $((now - last_change)) -gt 1200 ]; then echo "STALL: no checkpoint growth for 20 min (sub-segments done: $size)"; last_change=$now; fi
  if [ $((now - last_beat)) -gt 1800 ]; then echo "HEARTBEAT $(date +%H:%M) sub-segments done: $size, pieces finished: $(ls e2_*.json 2>/dev/null | wc -l)/50"; last_beat=$now; fi
  grep -q "QUEUE DONE" queue.log && { echo "QUEUE DONE"; exit 0; }
  sleep 60
done
