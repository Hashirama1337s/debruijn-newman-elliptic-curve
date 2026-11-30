#!/usr/bin/env bash
# BAR-E1 sweep driver: 2 workers pull segments from a queue (mkdir locks); each segment is rerun while sweep_e1.py exits 3
# (each invocation <= 540 s of work, under timeout 600). Logs: e1/seg_NN.log; driver log e1/driver.log.
cd <LAB>/tail || exit 1
SEGS=("2500 2750" "2750 3125" "3125 3750" "3750 5000" "5000 10000" "10000 30000" "30000 100000" "100000 1000000" "1000000 100000000" "100000000 10000000000" "10000000000 1000000000000")
worker() {
  for i in $(seq 1 11); do
    k=$(printf "%02d" $i)
    mkdir "e1/lock_$k" 2>/dev/null || continue
    set -- ${SEGS[$((i-1))]}
    rc=3; n=0
    while [ $rc -eq 3 ] && [ $n -lt 40 ]; do
      timeout 600 python <MEMCAP> 8 python sweep_e1.py $1 $2 e1/seg_$k 540 >> e1/seg_$k.log 2>&1
      rc=$?; n=$((n+1))
      echo "$(date +%H:%M:%S) worker $W seg $k invocation $n rc=$rc" >> e1/driver.log
    done
    echo "$(date +%H:%M:%S) worker $W seg $k FINISHED rc=$rc" >> e1/driver.log
  done
}
W=A worker & W=B worker & wait
echo "$(date +%H:%M:%S) ALL SEGMENTS DONE" >> e1/driver.log
