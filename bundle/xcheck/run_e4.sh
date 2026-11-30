#!/usr/bin/env bash
# BAR-E4 pieces E4-a..E4-d, each under a hard 600 s timeout (BAR-E4 P6). Run from <LAB>/xcheck after the seal.
set -u
MC="python <MEMCAP> 8"
mkdir -p results
piece=$1
case "$piece" in
  a) timeout 600 $MC python -I xcheck_eval.py results/xcheck_honest.json > results/e4a.log 2>&1; echo "exit $?" >> results/e4a.log ;;
  b) timeout 600 $MC python -I xcheck_eval.py results/xcheck_null.json --null > results/e4b.log 2>&1; echo "exit $?" >> results/e4b.log ;;
  c) (cd results && cp ../../cert/cert_core_ec.py ../../cert/cert_wind_ec.py . && rm -f wind_low.json wind_low.ckpt.jsonl && \
      ECDBN_FORM=11a timeout 600 $MC python cert_wind_ec.py wind_low 19 50 1/2 "5,-1/5;15,-1/5;15,1/5;5,1/5;5,-1/5" 30 25 > e4c.log 2>&1; echo "exit $?" >> e4c.log) ;;
  d) (cd results && cp ../../cert/cert_core_ec.py ../../cert/cert_wind_ec.py . && rm -f wind_high.json wind_high.ckpt.jsonl && \
      ECDBN_FORM=11a timeout 600 $MC python cert_wind_ec.py wind_high 19 50 1/2 "8996,-1/2;9000,-1/2;9000,1/2;8996,1/2;8996,-1/2" 30 25 > e4d.log 2>&1; echo "exit $?" >> e4d.log) ;;
esac
